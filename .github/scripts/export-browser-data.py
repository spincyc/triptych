"""Stage or check a local browser data mirror from a fully verified public site."""
from __future__ import annotations

import argparse
from contextlib import ExitStack
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import runpy
import stat
import sys
import tempfile
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = "browser-data.json"


def inventory(tool, snapshot: Path, topology: dict) -> dict:
    """Select served bytes, including projected catalogues and Bible book packs."""
    files = {}
    for name, entry in topology.items():
        path = PurePosixPath(name)
        if tool.SITE_DATA_ROOT not in path.parents or not stat.S_ISREG(entry.st_mode):
            continue
        if not tool._is_json_data_path(path.name):
            raise ValueError(f"unexpected browser data file {name}")
        files[name] = {"bytes": entry.st_size, "sha256": tool.sha256(snapshot / name)}
    if (tool.SITE_DATA_ROOT / "bibles.json").as_posix() not in files:
        raise ValueError("verified site has no browser data manifest")
    return {
        "schema": "triptych-browser-data-export/v1",
        "publication_manifest_sha256": tool.sha256(snapshot / "PUBLICATION-MANIFEST.json"),
        "site_checksums_sha256": tool.sha256(snapshot / "SHA256SUMS"),
        "files": files,
    }


def check_export(tool, directory: Path, files: dict, manifest: bytes) -> None:
    """Compare the entire mirror to independent expectations, including its manifest."""
    expected = {**files, MANIFEST: {"bytes": len(manifest), "sha256": hashlib.sha256(manifest).hexdigest()}}
    directories = {p.as_posix() for name in files for p in PurePosixPath(name).parents if p.parts}
    fd = os.open(directory, tool.DIRECTORY_OPEN_FLAGS)
    try:
        topology = tool._scan_artifact_topology(fd)
        if topology.keys() != directories | expected.keys():
            raise ValueError("browser export membership differs from the verified site")
        for name in directories:
            if not stat.S_ISDIR(topology[name].st_mode):
                raise ValueError(f"unsafe browser export directory {name}")
        for base, _, names, parent_fd in os.fwalk(".", dir_fd=fd, follow_symlinks=False):
            for name in names:
                relative = (PurePosixPath(base) / name).as_posix()
                row = expected.pop(relative, None)
                if row is None:
                    raise ValueError(f"unexpected browser export file {relative}")
                entry = topology[relative]
                if not stat.S_ISREG(entry.st_mode) or entry.st_nlink != 1 or entry.st_size != row["bytes"]:
                    raise ValueError(f"unsafe or wrong-sized browser export file {relative}")
                data = tool._read_artifact_regular_file(parent_fd, name, relative, entry)
                if hashlib.sha256(data).hexdigest() != row["sha256"]:
                    raise ValueError(f"browser export digest differs for {relative}")
        if expected:
            raise ValueError("incomplete browser export")
        tool._require_artifact_topology_matches(fd, topology)
        tool._require_path_matches_fd(directory, fd)
    finally:
        os.close(fd)


def export(tool, budget, *, check: bool) -> dict:
    scratch = tool.ROOT / ".scratch"
    scratch.mkdir(exist_ok=True)
    with ExitStack() as stack:
        scratch_fd = os.open(scratch, tool.DIRECTORY_OPEN_FLAGS)
        stack.callback(os.close, scratch_fd)
        parent = tool._descriptor_path(scratch_fd)
        stage = Path(stack.enter_context(tempfile.TemporaryDirectory(dir=parent))) / "mirror"
        report = {}
        expected = None

        def capture(snapshot, topology):
            nonlocal expected
            tool.validate_deployment_target(authorization, "github-pages", topology=topology)
            record = inventory(tool, snapshot, topology)
            files = record["files"]
            # Direct JSON links and same-origin HTML preloads must still resolve.
            preloads = {path for paths in tool.BROWSER_PAGE_PRELOADS.values() for path in paths}
            offload = frozenset(p for p in files if p.endswith(".json.gz") and p not in preloads)
            metrics = budget.measure_site(snapshot, project_offload=offload)
            warnings, errors = budget.evaluate_budget(metrics)
            if errors:
                raise ValueError("\n".join(errors))
            manifest = (json.dumps(record, sort_keys=True, indent=2) + "\n").encode()
            expected = files, manifest
            digest = hashlib.sha256(manifest).hexdigest()
            name = "browser-origin-" + digest
            if not check:
                stage.mkdir()
                fd = os.open(stage, tool.DIRECTORY_OPEN_FLAGS)
                try:
                    with tool.StagingWriter(fd) as writer:
                        for path in sorted(files):
                            writer.copy(snapshot / path, path)
                        writer.bytes(MANIFEST, manifest)
                        writer.finish()
                finally:
                    os.close(fd)
            report.update(
                directory=name, manifest_sha256=digest, files=len(files),
                bytes=sum(row["bytes"] for row in files.values()),
                projected_offload_files=len(offload),
                full_tar_gz_bytes=metrics["tar_gz_bytes"],
                tar_gz_headroom_bytes=metrics["tar_gz_headroom_bytes"],
                projected_tar_gz_bytes=metrics["projected_tar_gz_bytes"], warnings=warnings,
            )

        # Keep the mirror private until the verifier has checked the original
        # artifact topology again and all held source checks have completed.
        with tool.held_repository_inputs(prefetch_web=True):
            manifest = tool.load_manifest()
            publications = tool.validate_manifest(manifest, require_active_release=True)
            authorization = tool.artifact_authorization(manifest, tool.included_publications(publications, False))
            tool.verify_output(manifest, publications, tool.OUTPUT_ROOT / "site", False, verified_snapshot=capture)
        if expected is None:
            raise ValueError("verification returned without a browser data snapshot")
        target = parent / report["directory"]
        check_export(tool, target if check else stage, *expected)
        tool._require_path_matches_fd(scratch, scratch_fd)
        if not check:
            if os.path.lexists(target):
                raise ValueError("export already exists, use --check to compare it with the verified site")
            stage.rename(target)
        report["directory"] = (scratch / target.name).relative_to(tool.ROOT).as_posix()
        return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the existing local mirror to the verified site")
    args = parser.parse_args()
    tool = SimpleNamespace(**runpy.run_path(str(ROOT / "tools/public-alpha")))
    budget = SimpleNamespace(**runpy.run_path(str(Path(__file__).with_name("check-pages-artifact-budget.py"))))
    try:
        result = export(tool, budget, check=args.check)
    except (tool.ReleaseError, OSError, ValueError) as error:
        print(f"browser data export failed: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
