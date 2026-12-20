"""Prepare web-edition figures from a held, verified browser-product snapshot."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import _web_edition_figures as figures


def _host_toolchain() -> dict[str, str] | None:
    """Read the host TeX/Poppler banner lines matching `_web_edition_figures`."""
    try:
        pdflatex = subprocess.run(
            ["pdflatex", "--version"], capture_output=True, text=True, check=True,
        )
        pdftocairo = subprocess.run(
            ["pdftocairo", "-v"], capture_output=True, text=True, check=True,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    latex_line = (pdflatex.stdout.splitlines() or [""])[0].strip()
    cairo_text = (pdftocairo.stderr or pdftocairo.stdout).splitlines()
    cairo_line = (cairo_text or [""])[0].strip()
    if not latex_line or not cairo_line:
        return None
    return {"runner": "host", "pdflatex": latex_line, "pdftocairo": cairo_line}


def _reusable_local(out: Path, records: list[dict], runner: str) -> tuple[dict, dict[str, dict]] | None:
    """Return `(toolchain, reused_meta)` for verified unchanged SVGs in a local `out`."""
    try:
        manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if (not isinstance(manifest, dict)
            or manifest.get("schema") != figures.SCHEMA
            or manifest.get("generator") != figures.FIGURE_GENERATOR_VERSION):
        return None
    toolchain = manifest.get("toolchain")
    recorded = manifest.get("figures")
    if not isinstance(toolchain, dict) or toolchain.get("runner") != runner or not isinstance(recorded, dict):
        return None
    if runner == "host":
        current = _host_toolchain()
        if current != toolchain:
            return None
    for existing in out.iterdir():
        if not (existing.name == "manifest.json"
                or (existing.suffix == ".svg" and figures._ID.fullmatch(existing.stem))):
            raise figures.FigureError(f"figure output holds an unrelated file: {existing.name}")
    wanted: dict[str, dict] = {}
    for record in records:
        figure_id = record.get("id", "")
        if not figures._ID.fullmatch(figure_id):
            raise figures.FigureError("invalid figure identity")
        if figures.identity(record["tex"], record["inputs"]) != figure_id:
            raise figures.FigureError(f"figure source no longer matches its identity: {figure_id}")
        wanted.setdefault(figure_id, record)
    reused: dict[str, dict] = {}
    for figure_id in sorted(wanted):
        meta = recorded.get(figure_id)
        if (isinstance(meta, dict)
                and type(meta.get("bytes")) is int
                and isinstance(meta.get("sha256"), str)
                and figures._candidate(out, figure_id, meta) is not None):
            reused[figure_id] = {"bytes": meta["bytes"], "sha256": meta["sha256"]}
    return toolchain, reused


def _write_manifest(out: Path, manifest: dict) -> None:
    tmp = out / f".manifest.{os.getpid()}.tmp"
    tmp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, out / "manifest.json")


def _prune_extra_svgs(out: Path, wanted: set[str]) -> None:
    for existing in out.iterdir():
        if existing.suffix == ".svg" and figures._ID.fullmatch(existing.stem) and existing.stem not in wanted:
            existing.unlink()


def _prepare_local_incremental(root: Path, records: list[dict], out: Path, *, runner: str) -> dict | None:
    """Reuse verified unchanged SVGs in a local `out`, compiling only misses."""
    reusable = _reusable_local(out, records, runner)
    if reusable is None:
        return None
    toolchain, reused = reusable
    if not reused:
        return None
    wanted = {record["id"] for record in records}
    missing_by_id: dict[str, dict] = {}
    for record in records:
        figure_id = record["id"]
        if figure_id not in reused and figure_id not in missing_by_id:
            missing_by_id[figure_id] = record
    if not missing_by_id:
        if runner != "host":
            return None
        _prune_extra_svgs(out, wanted)
        manifest = {
            "schema": figures.SCHEMA,
            "generator": figures.FIGURE_GENERATOR_VERSION,
            "figures": reused,
            "toolchain": toolchain,
        }
        _write_manifest(out, manifest)
        return {"figures": len(reused), "out": str(out), "toolchain": toolchain}
    work_parent = Path(root).resolve() / ".scratch" / "web-figure-compile"
    work_parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix="inc-", dir=work_parent))
    try:
        compiled = figures.compile_figures(
            list(missing_by_id.values()), stage, root=root, runner=runner, candidates=None, force=True,
        )
        if compiled["toolchain"] != toolchain:
            return None
        _prune_extra_svgs(out, wanted)
        for figure_id in sorted(missing_by_id):
            target = out / f"{figure_id}.svg"
            tmp = out / f".{figure_id}.{os.getpid()}.tmp"
            shutil.copyfile(stage / f"{figure_id}.svg", tmp)
            os.replace(tmp, target)
        manifest = {
            "schema": figures.SCHEMA,
            "generator": figures.FIGURE_GENERATOR_VERSION,
            "figures": {**reused, **compiled["figures"]},
            "toolchain": compiled["toolchain"],
        }
        _write_manifest(out, manifest)
        return {"figures": len(manifest["figures"]), "out": str(out), "toolchain": compiled["toolchain"]}
    finally:
        shutil.rmtree(stage, ignore_errors=True)


def prepare(root: Path, products, out: Path, *, runner: str, candidates: Path | None = None,
            force: bool = False) -> dict:
    try:
        index = json.loads(products.files["web-editions/index.json"].read_bytes())
        if index.get("schema") != "triptych-web-editions/v1":
            raise figures.FigureError("unsupported web-edition product index")
        records = []
        for row in index["editions"]:
            if row["figures"]:
                edition = json.loads(products.files[row["path"]].read_bytes())
                records.extend(edition["figures"])
    except KeyError as error:
        raise figures.FigureError(f"web-edition products are not available: {error}") from error

    wanted = {record["id"] for record in records}
    if candidates is None and not force and not figures.check(out, wanted):
        return {"figures": len(wanted), "out": str(out), "status": "current"}
    if candidates is None and not force:
        incremental = _prepare_local_incremental(root, records, Path(out).absolute(), runner=runner)
        if incremental is not None:
            return incremental
    manifest = figures.compile_figures(records, out, root=root, runner=runner, candidates=candidates, force=force)
    return {"figures": len(manifest["figures"]), "out": str(out), "toolchain": manifest["toolchain"]}
