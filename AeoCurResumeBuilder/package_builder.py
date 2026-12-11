"""Deterministic DOCX ZIP packaging with OOXML font obfuscation."""
from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path

from font_embedding import font_guid, font_part_name, obfuscate_font

PACKAGE_TIMESTAMP = (2026, 1, 1, 0, 0, 0)


def _write_part(archive: zipfile.ZipFile, name: str, payload: bytes) -> None:
    info = zipfile.ZipInfo(name, date_time=PACKAGE_TIMESTAMP)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o100600 << 16
    archive.writestr(
        info,
        payload,
        compress_type=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    )


def build_package(parts: dict[str, bytes], fonts: dict[str, Path], output: Path) -> dict:
    font_paths = list(fonts.values())
    font_names = [path.name for path in font_paths]
    if len(font_names) != len(set(font_names)):
        raise ValueError("Embedded font filenames must be unique")
    if set(parts).intersection(f"word/fonts/{font_part_name(name)}" for name in font_names):
        raise ValueError("An OOXML part conflicts with an embedded font path")

    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, payload in parts.items():
            _write_part(archive, name, payload)
        for path in font_paths:
            guid = font_guid(path.name)
            part_name = f"word/fonts/{font_part_name(path.name)}"
            _write_part(archive, part_name, obfuscate_font(path.read_bytes(), guid))

    package_bytes = output.read_bytes()
    return {
        "path": str(output),
        "size": len(package_bytes),
        "sha256": hashlib.sha256(package_bytes).hexdigest(),
    }
