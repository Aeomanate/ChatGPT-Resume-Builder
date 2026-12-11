"""OOXML embedded-font identifiers and obfuscation."""
from __future__ import annotations
from uuid import UUID, uuid5
_FONT_NAMESPACE = UUID("b36f5c4a-91d2-4c0a-9b78-6f4b8c2a1d30")
def font_guid(filename: str) -> str:
    return str(uuid5(_FONT_NAMESPACE, filename)).upper()
def font_part_name(filename: str) -> str:
    return f"{font_guid(filename)}.odttf"
def _font_key(guid: str) -> bytes:
    raw = bytes.fromhex(guid.replace("-", ""))
    if len(raw) != 16:
        raise ValueError(f"Invalid embedded-font GUID: {guid!r}")
    return bytes((raw[3], raw[2], raw[1], raw[0], raw[5], raw[4], raw[7], raw[6], *raw[8:]))
def obfuscate_font(data: bytes, guid: str) -> bytes:
    if len(data) < 32:
        raise ValueError("Embedded font is shorter than the 32-byte obfuscation prefix")
    key = _font_key(guid)
    return bytes(value ^ key[index % 16] if index < 32 else value for index, value in enumerate(data))
