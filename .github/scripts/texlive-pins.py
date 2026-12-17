"""Read the immutable image, archive and package pins shared by both manual jobs."""

import datetime
import os
from pathlib import Path
import re

import yaml

env = yaml.safe_load(Path(".github/workflows/pages.yml").read_text(encoding="utf-8"))["env"]
pins = {
    "image": env["TEXLIVE_IMAGE"],
    "base": env["ARCH_IMAGE"],
    "snapshot": env["ARCH_SNAPSHOT"],
    "packages": " ".join(env["ARCH_PACKAGES"].split()),
}
for key, pattern in {
    "image": r"ghcr\.io/[a-z0-9._/-]+@sha256:[0-9a-f]{64}",
    "base": r"[a-z0-9._/-]+@sha256:[0-9a-f]{64}",
    "snapshot": r"[0-9]{4}/[0-9]{2}/[0-9]{2}",
    "packages": r"[a-z0-9][a-z0-9.+_-]*( [a-z0-9][a-z0-9.+_-]*)*",
}.items():
    if not isinstance(pins[key], str) or not re.fullmatch(pattern, pins[key]):
        raise SystemExit(f"Invalid {key} in the Pages toolchain declaration")
datetime.datetime.strptime(pins["snapshot"], "%Y/%m/%d")
owner = os.environ["GITHUB_REPOSITORY_OWNER"].lower()
if not re.fullmatch(r"[a-z0-9-]+", owner):
    raise SystemExit("Invalid image owner")
pins["tag"] = f"ghcr.io/{owner}/triptych-texlive:{pins['snapshot'].replace('/', '-')}"

with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
    for key, value in pins.items():
        print(f"{key}={value}", file=output)
        print(f"{key}={value}")
