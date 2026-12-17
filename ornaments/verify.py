"""Verify a Bookplate ornament pack. Only Python's standard library is needed."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from struct import unpack
from zipfile import ZipFile, ZipInfo, ZIP_STORED
import json
import sys
import zlib

ROOT = Path(__file__).resolve().parent
PACK = ROOT / "Bookplate"
PRINTS = {
    "The night desk.png": "1e4c4f4e48dbf2eac56028edd0f30dd03f9c41e3073ba5e73aa57d0d7d9ca01d",
    "Herbarium.png": "d12dd5c356e123f998fe829687a900be0131019bc38f60b0ea94ec19eeb9f591",
    "Moon lake.png": "7fd7e5d2d312f21d662c7496db41e3e2226822a6b4cc5a0d4aaa96f18a097576",
}
EXTRA = {"My print.png", "This month.png", "My reading year.png"}
ALLOWED = set(PRINTS) | {"ornaments.json", "READ-ME.txt"}
ARCHIVE = "Bookplate-ornaments.zip"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(items):
    obj = dict(items)
    require(len(obj) == len(items), "Duplicate key")
    return obj


def check_settings(raw):
    data = json.loads(raw, object_pairs_hook=unique)
    require(isinstance(data, dict) and set(data) == set(PRINTS) | EXTRA, "Unexpected file names")
    for name, fields in data.items():
        keys = {"tap", "info"} if name in PRINTS else {"tap"}
        require(isinstance(fields, dict) and set(fields) == keys, "Unexpected fields for " + name)
        require(fields["tap"] == "zoom", "Only built-in zoom is allowed")
        if name in PRINTS:
            info = fields["info"]
            require(isinstance(info, str) and 0 < len(info.encode()) <= 160 and info.isprintable(), "Caption")
    return data


def check_png(name, data):
    require(sha256(data).hexdigest() == PRINTS[name], "Changed artwork " + name)
    require(data[:8] == b"\x89PNG\r\n\x1a\n", "Signature")
    pos, pixels, types = 8, bytearray(), []
    while pos < len(data):
        n, kind = unpack(">I4s", data[pos:pos+8])
        payload = data[pos+8:pos+8+n]
        crc, = unpack(">I", data[pos+8+n:pos+12+n])
        require(crc == zlib.crc32(kind + payload), "Bad PNG checksum")
        types.append(kind)
        if kind == b"IHDR":
            require(unpack(">IIBBBBB", payload) == (1264, 1680, 8, 2, 0, 0, 0), "PNG dimensions")
        if kind == b"IDAT":
            pixels.extend(payload)
        pos += 12 + n
    require(types[0] == b"IHDR" and types[-1] == b"IEND" and pos == len(data), "PNG structure")
    rows = zlib.decompress(pixels)
    stride = 1 + 3 * 1264
    require(len(rows) == stride * 1680 and max(rows[::stride]) <= 4, "PNG data")


def build():
    out = BytesIO()
    with ZipFile(out, "w", compression=ZIP_STORED) as archive:
        for name in sorted(ALLOWED):
            path = PACK / name
            require(path.is_file() and not path.is_symlink(), name)
            raw = path.read_bytes()
            if name in PRINTS:
                check_png(name, raw)
            elif name == "ornaments.json":
                check_settings(raw)
            else:
                require("personal use" in raw.decode("utf-8"), "Missing print terms")
            item = ZipInfo("Bookplate/" + name, (2026, 12, 17, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, raw)
    raw = out.getvalue()
    with ZipFile(BytesIO(raw)) as z:
        require(z.namelist() == ["Bookplate/" + n for n in sorted(ALLOWED)], "Wrong paths")
        require(z.testzip() is None, "Archive checksum")
        for n in ALLOWED:
            require(z.read("Bookplate/" + n) == (PACK / n).read_bytes(), "Changed file")
    return raw


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("Usage: python3 verify.py [downloaded-zip]")
    result = build()
    digest = sha256(result).hexdigest()
    require((ROOT / "SHA256SUMS").read_text().strip() == digest + "  " + ARCHIVE, "Wrong checksum")
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])
        require(path.stat().st_size == len(result) and path.read_bytes() == result, "ZIP mismatch")
    print("Verified 3 prints, 6 zoom settings and 5 ZIP entries.")
    print(digest, ARCHIVE)
