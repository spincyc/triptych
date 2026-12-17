"""Check the manual print job's single PDF and portable receipt before upload."""

import hashlib
import json
import os
from pathlib import Path
import subprocess

destination = Path(os.environ["PRINT_OUT"])
pdfs = sorted(destination.glob("*.pdf"))
if len(pdfs) != 1:
    raise SystemExit(f"Expected exactly one PDF, found {len(pdfs)}")
receipts = sorted(destination.glob("*.print.json"))
if len(receipts) != 1:
    raise SystemExit(f"Expected exactly one print receipt, found {len(receipts)}")
receipt = receipts[0]
evidence = json.loads(receipt.read_text(encoding="utf-8"))
selection = json.loads((destination / "selection.json").read_text(encoding="utf-8"))
if evidence.get("status") != "built" or evidence.get("output_format") != "pdf":
    raise SystemExit("The receipt does not attest a completed PDF build")
if evidence.get("document", {}).get("id") != selection["document"]["id"]:
    raise SystemExit("The receipt names a different document from the validated selection")
if evidence.get("path_base") != "receipt-directory":
    raise SystemExit("The saved receipt must use portable paths relative to its directory")
output_name = evidence.get("output")
if (not isinstance(output_name, str) or not output_name
        or output_name in {".", ".."} or "\\" in output_name
        or Path(output_name).name != output_name):
    raise SystemExit("The receipt output must be a plain filename")
if evidence.get("receipt") != receipt.name:
    raise SystemExit("The receipt does not name its own portable filename")
output = receipt.parent / output_name
if receipt.is_symlink() or output.is_symlink() or pdfs[0].is_symlink():
    raise SystemExit("The generated PDF and receipt must not be symlinks")
if output.resolve() != pdfs[0].resolve():
    raise SystemExit("The receipt names a different output PDF")
with pdfs[0].open("rb") as pdf:
    digest = hashlib.file_digest(pdf, "sha256").hexdigest()
if evidence.get("output_sha256") != digest:
    raise SystemExit("The generated PDF does not match its receipt hash")
if evidence.get("bytes") != pdfs[0].stat().st_size or not evidence["bytes"]:
    raise SystemExit("The generated PDF does not match its receipt extent")
subprocess.run(["git", "diff", "--exit-code"], check=True)
print(f"Generated {pdfs[0].name} and {receipt.name}")
