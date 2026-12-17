"""Bind the manual Acta transfer to the exact refs verified before the upload."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import _parallel_mass_repo as acta

MIN_MAIN_COMMITS = 20


def verify_refs(repo: Path, expected: str) -> None:
    head, refs = acta._repo_ref_snapshot(repo)
    if head != "refs/heads/main" or hashlib.sha256(refs.encode()).hexdigest() != expected:
        raise acta.PublishRepoError("Acta HEAD or refs differ from the verified build")
    if int(acta._git(repo, "rev-list", "--count", head)) < MIN_MAIN_COMMITS:
        raise acta.PublishRepoError(f"Acta main contains fewer than {MIN_MAIN_COMMITS} commits")
    for obj in ("main:README.md", "main:LICENSE", "main:THIRD_PARTY.md", "atlas:atlas/manifest.json"):
        acta._git(repo, "cat-file", "-e", obj)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("verify", "publish", "fetchback"))
    parser.add_argument("--confirm-replace-derived-repo", action="store_true")
    args = parser.parse_args()
    if os.environ["TARGET_REPO"] != "spincyc/acta-missalis":
        raise SystemExit("Only spincyc/acta-missalis is covered by the publication authority")
    url = "https://github.com/spincyc/acta-missalis.git"
    repo = Path(os.environ["OUT_REPO"])

    if args.stage == "verify":
        summary = json.loads(Path(os.environ["SUMMARY_JSON"]).read_text(encoding="utf-8"))
        digest = summary["ref_map_sha256"]
        verification = summary["determinism_verification"]
        if (summary["repository"] != acta.REPO_SLUG or summary["status"] != "ok"
                or summary["leak_scan"]["status"] != "clean"
                or summary["gc_verification"]["fsck_after_gc"] != "clean"
                or not verification["deterministic"] or verification["ref_map_sha256"] != digest):
            raise SystemExit("Acta build has no matching verified summary")
        acta._check_owned_output(repo)
        acta._git(repo, "fsck", "--strict")
        verify_refs(repo, digest)
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            print(f"refs={digest}", file=output)
        return

    if (os.environ["DO_PUBLISH"] != "true" or os.environ["GITHUB_REF"] != "refs/heads/main"
            or os.environ["GITHUB_EVENT_NAME"] != "workflow_dispatch"):
        raise SystemExit("Acta publication requires an explicit dispatch from main")
    digest = os.environ["VERIFIED_REFS"]
    if args.stage == "publish":
        if not os.environ.get("ACTA_MISSALIS_PUSH_TOKEN"):
            raise SystemExit("Acta publication requires the dedicated publication token")
        acta._check_owned_output(repo)
        verify_refs(repo, digest)
        report = acta._push_derived_repo(repo, url, confirm_replace=args.confirm_replace_derived_repo, dry_run=False)
        print(json.dumps(report))
        return

    # A fresh, isolated clone catches both an incomplete transfer and corrupt
    # date ordering after compaction of the year-shifted history.
    with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as temp:
        clone = Path(temp) / "acta.git"
        subprocess.run(["git", "-c", "fetch.writeCommitGraph=false", "clone", "--bare", url, str(clone)], check=True)
        acta._git(clone, "config", "gc.writeCommitGraph", "false")
        print(json.dumps(acta.verify_gc_and_commit_graph(clone)))
        verify_refs(clone, digest)


if __name__ == "__main__":
    main()
