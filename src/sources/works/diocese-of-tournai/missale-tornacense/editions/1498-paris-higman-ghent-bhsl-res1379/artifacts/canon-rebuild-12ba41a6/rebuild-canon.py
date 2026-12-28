"""Extract the Tournai Canon exactly. Usage: python3 rebuild-canon.py PARENT.zip OUTPUT.pdf"""

from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile


PARENT = "1c403b1cf1e0ca3c9d69c63f2f9bdb190e342cfa342358a9fb5624831ce40332"


def stream(attributes, data):
    header = f"<< {attributes} /Length {len(data)} >>\nstream\n"
    return header.encode("ascii") + data + b"\nendstream"


def facsimile(archive):
    pages = json.loads(archive.read("sequence.json"))["pages"][303:307]
    if [p["page_id"] for p in pages] != ["PP307", "PP308", "PP309", "PP310"]:
        raise ValueError("unexpected page sequence")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Count 4 /Kids [3 0 R 6 0 R 9 0 R 12 0 R] >>",
    ]
    for page in pages:
        jpeg = archive.read(page["path"])
        if sha256(jpeg).hexdigest() != page["sha256"]:
            raise ValueError(page["path"])
        width, height = page["width"], page["height"]
        image = len(objects) + 2
        objects.append((
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width} {height}] "
            f"/Resources << /XObject << /Im {image} 0 R >> >> /Contents {image + 1} 0 R >>"
        ).encode("ascii"))
        objects.append(stream(
            f"/Type /XObject /Subtype /Image /Width {width} /Height {height} "
            "/ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode", jpeg
        ))
        objects.append(stream("", f"q {width} 0 0 {height} 0 0 cm /Im Do Q".encode("ascii")))

    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    xref = f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n"
    for number, data in enumerate(objects, start=1):
        xref += f"{len(output):010} 00000 n \n"
        output.extend(f"{number} 0 obj\n".encode("ascii") + data + b"\nendobj\n")
    trailer = f"trailer\n<< /Root 1 0 R /Size {len(objects) + 1} >>\nstartxref\n{len(output)}\n%%EOF\n"
    output.extend((xref + trailer).encode("ascii"))
    return output


if __name__ == "__main__":
    source, target = map(Path, sys.argv[1:])
    if sha256(source.read_bytes()).hexdigest() != PARENT:
        raise ValueError("unexpected source archive")
    with ZipFile(source) as original:
        pdf = facsimile(original)
    with target.open("xb") as dest:
        dest.write(pdf)
    print(sha256(pdf).hexdigest())
