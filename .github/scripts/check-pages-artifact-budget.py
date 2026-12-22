#!/usr/bin/env python3
"""Check GitHub Pages artifact budgets and emit a step summary breakdown."""

from __future__ import annotations

import argparse
from collections import defaultdict
import gzip
import io
import json
import os
from pathlib import Path
import sys
import tarfile
import tomllib

_BUDGET_CONFIG = tomllib.loads(
    (Path(__file__).resolve().parents[2] / "release/pages-budget.toml").read_text(encoding="utf-8")
)["github_pages"]

UNCOMPRESSED_WARN = int(_BUDGET_CONFIG["uncompressed_warn_bytes"])
UNCOMPRESSED_FAIL = int(_BUDGET_CONFIG["uncompressed_fail_bytes"])
COMPRESSED_TAR_GZ_WARN = int(_BUDGET_CONFIG["compressed_tar_gz_warn_bytes"])
COMPRESSED_TAR_GZ_FAIL = int(_BUDGET_CONFIG["compressed_tar_gz_fail_bytes"])
FILES_WARN = int(_BUDGET_CONFIG["files_warn"])
FILES_FAIL = int(_BUDGET_CONFIG["files_fail"])
SINGLE_FILE_WARN = int(_BUDGET_CONFIG["single_file_warn_bytes"])
SINGLE_FILE_FAIL = int(_BUDGET_CONFIG["single_file_fail_bytes"])
MANIFEST_FILE_FAIL = int(_BUDGET_CONFIG["manifest_file_fail_bytes"])


class _CountingSink(io.RawIOBase):
    def __init__(self) -> None:
        self.count = 0

    def writable(self) -> bool:
        return True

    def write(self, data: bytes | bytearray | memoryview) -> int:
        length = len(data)
        self.count += length
        return length


def _fmt_mb(num_bytes: int) -> str:
    return f"{num_bytes / 1_000_000:.2f} MB"


def _tar_gz_size(files) -> int:
    sink = _CountingSink()
    # Measure the same level-6 stream for the full site and any projection.
    with gzip.GzipFile(filename="", mode="wb", fileobj=sink, compresslevel=6, mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w|") as tar:
            for rel, path in files:
                tar.add(path, arcname=rel, recursive=False)
    return sink.count


def measure_site(site_dir: Path, *, measure_tar_gz: bool = True,
                 project_offload: frozenset[str] | None = None) -> dict:
    if not site_dir.is_dir():
        raise ValueError(f"site directory does not exist: {site_dir}")
    total_bytes = 0
    total_files = 0
    largest_path = ""
    largest_bytes = 0
    manifest_bytes = 0
    checksums_bytes = 0
    by_top: dict[str, list[int]] = defaultdict(lambda: [0, 0])  # [files, bytes]
    file_entries: list[tuple[str, Path]] = []

    for path in sorted(site_dir.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"symlink inside site artifact: {path.relative_to(site_dir)}")
        if not path.is_file():
            continue
        rel = path.relative_to(site_dir).as_posix()
        size = path.stat().st_size
        total_files += 1
        total_bytes += size
        if size > largest_bytes:
            largest_bytes = size
            largest_path = rel
        if rel == "PUBLICATION-MANIFEST.json":
            manifest_bytes = size
        elif rel == "SHA256SUMS":
            checksums_bytes = size
        top = rel.split("/", 1)[0] if "/" in rel else "(root)"
        by_top[top][0] += 1
        by_top[top][1] += size
        file_entries.append((rel, path))

    tar_gz_bytes = _tar_gz_size(file_entries) if measure_tar_gz else None
    metrics = {
        "total_bytes": total_bytes,
        "total_files": total_files,
        "largest_path": largest_path,
        "largest_bytes": largest_bytes,
        "manifest_bytes": manifest_bytes,
        "checksums_bytes": checksums_bytes,
        "tar_gz_bytes": tar_gz_bytes,
        "tar_gz_headroom_bytes": COMPRESSED_TAR_GZ_FAIL - tar_gz_bytes if measure_tar_gz else None,
        "by_top": {k: {"files": v[0], "bytes": v[1]} for k, v in sorted(by_top.items(), key=lambda item: -item[1][1])},
    }
    if project_offload is not None:
        if not measure_tar_gz:
            raise ValueError("offload projection requires full archive measurement")
        # A second measurement is opt-in. The deployment gate always uses the full site.
        metrics["projected_tar_gz_bytes"] = _tar_gz_size(
            (name, path) for name, path in file_entries if name not in project_offload
        )
    return metrics


def evaluate_budget(metrics: dict) -> tuple[list[str], list[str]]:
    warnings: list[str] = []
    errors: list[str] = []

    total_bytes = metrics["total_bytes"]
    total_files = metrics["total_files"]
    largest_bytes = metrics["largest_bytes"]
    largest_path = metrics["largest_path"]
    manifest_bytes = metrics["manifest_bytes"]
    checksums_bytes = metrics["checksums_bytes"]
    tar_gz_bytes = metrics.get("tar_gz_bytes")

    if total_bytes >= UNCOMPRESSED_FAIL:
        errors.append(f"uncompressed site size {_fmt_mb(total_bytes)} >= hard limit {_fmt_mb(UNCOMPRESSED_FAIL)}")
    elif total_bytes >= UNCOMPRESSED_WARN:
        warnings.append(f"uncompressed site size {_fmt_mb(total_bytes)} >= warning threshold {_fmt_mb(UNCOMPRESSED_WARN)}")

    if total_files >= FILES_FAIL:
        errors.append(f"site file count {total_files:,} >= hard limit {FILES_FAIL:,}")
    elif total_files >= FILES_WARN:
        warnings.append(f"site file count {total_files:,} >= warning threshold {FILES_WARN:,}")

    if largest_bytes >= SINGLE_FILE_FAIL:
        errors.append(
            f"largest file {largest_path} ({_fmt_mb(largest_bytes)}) >= hard limit {_fmt_mb(SINGLE_FILE_FAIL)}"
        )
    elif largest_bytes >= SINGLE_FILE_WARN:
        warnings.append(
            f"largest file {largest_path} ({_fmt_mb(largest_bytes)}) >= warning threshold {_fmt_mb(SINGLE_FILE_WARN)}"
        )

    if manifest_bytes >= MANIFEST_FILE_FAIL:
        errors.append(
            f"PUBLICATION-MANIFEST.json ({_fmt_mb(manifest_bytes)}) >= hard limit {_fmt_mb(MANIFEST_FILE_FAIL)}"
        )
    if checksums_bytes >= MANIFEST_FILE_FAIL:
        errors.append(
            f"SHA256SUMS ({_fmt_mb(checksums_bytes)}) >= hard limit {_fmt_mb(MANIFEST_FILE_FAIL)}"
        )

    if tar_gz_bytes is not None:
        if tar_gz_bytes >= COMPRESSED_TAR_GZ_FAIL:
            errors.append(
                f"compressed Pages tar.gz {_fmt_mb(tar_gz_bytes)} >= hard limit {_fmt_mb(COMPRESSED_TAR_GZ_FAIL)}"
            )
        elif tar_gz_bytes >= COMPRESSED_TAR_GZ_WARN:
            warnings.append(
                f"compressed Pages tar.gz {_fmt_mb(tar_gz_bytes)} >= warning threshold {_fmt_mb(COMPRESSED_TAR_GZ_WARN)}"
            )

    return warnings, errors


def format_summary_markdown(metrics: dict, warnings: list[str], errors: list[str]) -> str:
    lines = [
        "## GitHub Pages Artifact Budget",
        "",
        "| Metric | Measured | Warn | Hard Limit |",
        "| --- | ---: | ---: | ---: |",
        f"| Uncompressed site | {_fmt_mb(metrics['total_bytes'])} | {_fmt_mb(UNCOMPRESSED_WARN)} | {_fmt_mb(UNCOMPRESSED_FAIL)} |",
    ]
    if metrics.get("tar_gz_bytes") is not None:
        lines.append(
            f"| Compressed tar.gz | {_fmt_mb(metrics['tar_gz_bytes'])} | {_fmt_mb(COMPRESSED_TAR_GZ_WARN)} | {_fmt_mb(COMPRESSED_TAR_GZ_FAIL)} |"
        )
    lines.extend([
        f"| Total files | {metrics['total_files']:,} | {FILES_WARN:,} | {FILES_FAIL:,} |",
        f"| Largest file (`{metrics['largest_path']}`) | {_fmt_mb(metrics['largest_bytes'])} | {_fmt_mb(SINGLE_FILE_WARN)} | {_fmt_mb(SINGLE_FILE_FAIL)} |",
        f"| `PUBLICATION-MANIFEST.json` | {_fmt_mb(metrics['manifest_bytes'])} | — | {_fmt_mb(MANIFEST_FILE_FAIL)} |",
        f"| `SHA256SUMS` | {_fmt_mb(metrics['checksums_bytes'])} | — | {_fmt_mb(MANIFEST_FILE_FAIL)} |",
        "",
    ])
    if metrics.get("tar_gz_bytes") is not None:
        remaining = COMPRESSED_TAR_GZ_FAIL - metrics["tar_gz_bytes"]
        lines.extend([f"Compressed archive margin to the hard limit is {_fmt_mb(remaining)}.", ""])
    lines.extend([
        "### Top-level directory breakdown",
        "",
        "| Directory | Files | Size |",
        "| --- | ---: | ---: |",
    ])
    for name, stats in metrics["by_top"].items():
        lines.append(f"| `{name}` | {stats['files']:,} | {_fmt_mb(stats['bytes'])} |")
    if warnings:
        lines.extend(["", "### Warnings", *[f"- {w}" for w in warnings]])
    if errors:
        lines.extend(["", "### Budget failures", *[f"- {e}" for e in errors]])
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site_dir", type=Path, help="Path to the verified site directory")
    parser.add_argument("--no-tar-gz", action="store_true", help="Skip streaming tar.gz size measurement")
    parser.add_argument("--json", action="store_true", help="Print JSON metrics to stdout")
    args = parser.parse_args(argv)

    try:
        metrics = measure_site(args.site_dir, measure_tar_gz=not args.no_tar_gz)
    except ValueError as exc:
        print(f"pages-budget error: {exc}", file=sys.stderr)
        return 2
    warnings, errors = evaluate_budget(metrics)
    summary = format_summary_markdown(metrics, warnings, errors)

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as handle:
            handle.write(summary)

    if args.json:
        print(json.dumps({**metrics, "warnings": warnings, "errors": errors}, indent=2, sort_keys=True))
    else:
        print(summary, end="")
    for warning in warnings:
        print(f"WARNING: {warning}", file=sys.stderr)
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
