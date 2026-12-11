"""Deterministic DOCX ZIP packaging."""
from __future__ import annotations
import hashlib
import zipfile
from pathlib import Path

def build_package(parts: dict[str,bytes],fonts: dict[str,Path],output: Path) -> dict:
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,payload in parts.items():
            info=zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o600<<16
            archive.writestr(info,payload,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
        for name,path in fonts.items():
            info=zipfile.ZipInfo(f"word/fonts/{name}",date_time=(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o600<<16
            archive.writestr(info,path.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    return {"path":str(output),"size":output.stat().st_size,"sha256":hashlib.sha256(output.read_bytes()).hexdigest(),"entries":len(parts)+len(fonts)}
