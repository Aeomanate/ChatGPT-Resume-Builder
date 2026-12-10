#!/usr/bin/env python3
"""Rebuild the OOXML ZIP container using the recorded package metadata."""
from __future__ import annotations
import hashlib, json, zipfile
from pathlib import Path

class NonSeekableOutput:
    """Use ZIP data descriptors, matching the source package's writer behavior."""
    def __init__(self, path: Path): self.file = path.open("wb")
    def write(self, data): return self.file.write(data)
    def tell(self): return self.file.tell()
    def flush(self): return self.file.flush()
    def close(self): self.file.close()
    def seekable(self): return False

def _patch_zip_metadata(path: Path) -> None:
    data = bytearray(path.read_bytes())
    pos = 0
    while True:
        pos = data.find(b"PK\x03\x04", pos)
        if pos < 0: break
        flags = int.from_bytes(data[pos + 6:pos + 8], "little") | 0x800
        data[pos + 6:pos + 8] = flags.to_bytes(2, "little")
        name_len = int.from_bytes(data[pos + 26:pos + 28], "little")
        extra_len = int.from_bytes(data[pos + 28:pos + 30], "little")
        descriptor = data.find(b"PK\x07\x08", pos + 30 + name_len + extra_len)
        if descriptor < 0: raise RuntimeError("ZIP data descriptor missing")
        pos = descriptor + 16
    pos = 0
    while True:
        pos = data.find(b"PK\x01\x02", pos)
        if pos < 0: break
        flags = int.from_bytes(data[pos + 8:pos + 10], "little") | 0x800
        data[pos + 8:pos + 10] = flags.to_bytes(2, "little")
        data[pos + 38:pos + 42] = (0).to_bytes(4, "little")
        name_len = int.from_bytes(data[pos + 28:pos + 30], "little")
        extra_len = int.from_bytes(data[pos + 30:pos + 32], "little")
        comment_len = int.from_bytes(data[pos + 32:pos + 34], "little")
        pos += 46 + name_len + extra_len + comment_len
    path.write_bytes(data)

def build_package(parts: dict[str, bytes], manifest_path: Path, output: Path) -> dict:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = manifest["entries"]
    if list(parts) != [entry["name"] for entry in entries]:
        raise RuntimeError("Package part names/order differ from package manifest")
    output.parent.mkdir(parents=True, exist_ok=True)
    stream = NonSeekableOutput(output)
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for entry in entries:
            info = zipfile.ZipInfo(entry["name"], tuple(entry["date_time"]))
            info.compress_type = entry["compress_type"]
            info.create_system = entry["create_system"]
            info.create_version = entry["create_version"]
            info.extract_version = entry["extract_version"]
            info.flag_bits = entry["flag_bits"] & ~0x8
            info.internal_attr = entry["internal_attr"]
            info.external_attr = entry["external_attr"]
            info.extra = bytes.fromhex(entry["extra"])
            info.comment = bytes.fromhex(entry["comment"])
            info._compresslevel = entry["compress_level"]
            archive.writestr(info, parts[entry["name"]], compress_type=entry["compress_type"], compresslevel=entry["compress_level"])
    stream.flush(); stream.close(); _patch_zip_metadata(output)
    with zipfile.ZipFile(output) as check:
        actual = check.infolist()
        if [x.filename for x in actual] != [x["name"] for x in entries]:
            raise RuntimeError("Generated ZIP entry order differs from package manifest")
        for info, expected in zip(actual, entries):
            stable = ("date_time", "compress_type", "flag_bits", "create_system", "create_version", "extract_version", "external_attr", "internal_attr", "extra", "comment")
            for field in stable:
                want = tuple(expected[field]) if field == "date_time" else (bytes.fromhex(expected[field]) if field in ("extra", "comment") else expected[field])
                if getattr(info, field) != want:
                    raise RuntimeError(f"ZIP metadata mismatch for {info.filename}: {field}")
        if check.comment.decode("utf-8") != manifest["archive_comment"]:
            raise RuntimeError("ZIP archive comment mismatch")
    digest = hashlib.sha1(output.read_bytes()).hexdigest()
    return {"sha1": digest, "size": output.stat().st_size, "entries": len(entries)}
