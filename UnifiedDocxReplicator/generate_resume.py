#!/usr/bin/env python3
"""Build the original DOCX from separated content, structure, formatting and package data."""
from __future__ import annotations
import argparse, hashlib, json, zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT=Path(__file__).resolve().parent
DEFS=ROOT/'definitions'
DEFAULT_OUTPUT=ROOT/'generated/reconstructed.docx'

def xml_text(value: str) -> str:
    return escape(value, {'"':'&quot;'})

def emit_node(node: dict, text_nodes: list[str] | None = None) -> str:
    tag=node['tag']
    attrs=''.join(f' {k}="{xml_text(v)}"' for k,v in node['attrs'])
    content=node['content']
    if not content: return f'<{tag}{attrs}/>'
    body=[]
    for item in content:
        if 'text_ref' in item:
            if text_nodes is None: raise RuntimeError('Text reference without content source')
            body.append(xml_text(text_nodes[item['text_ref']]))
        elif 'text' in item: body.append(xml_text(item['text']))
        else: body.append(emit_node(item['element'],text_nodes))
    return f'<{tag}{attrs}>'+''.join(body)+f'</{tag}>'

def load_xml(name: str) -> bytes:
    if name=='word/document.xml':
        model=json.loads((DEFS/'document_structure.json').read_text(encoding='utf-8'))
        content=json.loads((DEFS/'content.json').read_text(encoding='utf-8'))['text_nodes']
        text_nodes=content
    elif name=='word/styles.xml': model=json.loads((DEFS/'formatting/styles.json').read_text(encoding='utf-8')); text_nodes=None
    elif name=='word/numbering.xml': model=json.loads((DEFS/'formatting/numbering.json').read_text(encoding='utf-8')); text_nodes=None
    elif name=='word/settings.xml': model=json.loads((DEFS/'formatting/settings.json').read_text(encoding='utf-8')); text_nodes=None
    elif name=='word/fontTable.xml': model=json.loads((DEFS/'formatting/font_table.json').read_text(encoding='utf-8')); text_nodes=None
    elif name=='word/theme/theme1.xml': model=json.loads((DEFS/'formatting/theme.json').read_text(encoding='utf-8')); text_nodes=None
    elif name=='[Content_Types].xml': model=json.loads((DEFS/'package/content_types.json').read_text(encoding='utf-8')); text_nodes=None
    elif name=='_rels/.rels': model=json.loads((DEFS/'package/relationships/root.json').read_text(encoding='utf-8')); text_nodes=None
    elif name=='word/_rels/document.xml.rels': model=json.loads((DEFS/'package/relationships/document.json').read_text(encoding='utf-8')); text_nodes=None
    elif name=='word/_rels/fontTable.xml.rels': model=json.loads((DEFS/'package/relationships/font_table.json').read_text(encoding='utf-8')); text_nodes=None
    else: raise RuntimeError(f'No XML definition for {name}')
    return (model['declaration']+model['separator']+emit_node(model['root'],text_nodes)).encode('utf-8')

class NonSeekableOutput:
    """Force standard ZIP data descriptors, matching the target archive format."""
    def __init__(self,path: Path): self.file=path.open('wb')
    def write(self,data): return self.file.write(data)
    def tell(self): return self.file.tell()
    def flush(self): return self.file.flush()
    def close(self): self.file.close()
    def seekable(self): return False

def patch_zip_metadata(path: Path) -> None:
    data=bytearray(path.read_bytes())
    pos=0
    while True:
        pos=data.find(b'PK\x03\x04',pos)
        if pos<0: break
        flags=int.from_bytes(data[pos+6:pos+8],'little')|0x800
        data[pos+6:pos+8]=flags.to_bytes(2,'little')
        name_len=int.from_bytes(data[pos+26:pos+28],'little')
        extra_len=int.from_bytes(data[pos+28:pos+30],'little')
        descriptor=data.find(b'PK\x07\x08',pos+30+name_len+extra_len)
        if descriptor<0: raise RuntimeError('ZIP data descriptor missing')
        pos=descriptor+16
    pos=0
    while True:
        pos=data.find(b'PK\x01\x02',pos)
        if pos<0: break
        flags=int.from_bytes(data[pos+8:pos+10],'little')|0x800
        data[pos+8:pos+10]=flags.to_bytes(2,'little')
        data[pos+38:pos+42]=(0).to_bytes(4,'little')
        name_len=int.from_bytes(data[pos+28:pos+30],'little')
        extra_len=int.from_bytes(data[pos+30:pos+32],'little')
        comment_len=int.from_bytes(data[pos+32:pos+34],'little')
        pos+=46+name_len+extra_len+comment_len
    path.write_bytes(data)

def build(output: Path) -> None:
    manifest=json.loads((DEFS/'package_manifest.json').read_text(encoding='utf-8'))
    payloads={}
    for entry in manifest['entries']:
        name=entry['name']
        if name.endswith(('.xml','.rels')): payloads[name]=load_xml(name)
        elif name.startswith('word/fonts/'): payloads[name]=(DEFS/'assets/fonts'/Path(name).name).read_bytes()
        else: raise RuntimeError(f'No source definition for package entry: {name}')
    output.parent.mkdir(parents=True,exist_ok=True)
    stream=NonSeekableOutput(output)
    with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
        for entry in manifest['entries']:
            info=zipfile.ZipInfo(entry['name'],tuple(entry['date_time']))
            info.compress_type=entry['compress_type']; info.create_system=entry['create_system']
            info.create_version=entry['create_version']; info.extract_version=entry['extract_version']
            info.flag_bits=entry['flag_bits'] & ~0x8; info.internal_attr=entry['internal_attr']
            info.external_attr=entry['external_attr']; info.extra=bytes.fromhex(entry['extra'])
            info.comment=bytes.fromhex(entry['comment']); info._compresslevel=entry['compress_level']
            archive.writestr(info,payloads[entry['name']],compress_type=entry['compress_type'],compresslevel=entry['compress_level'])
    stream.flush()
    stream.close()
    patch_zip_metadata(output)
    with zipfile.ZipFile(output) as check:
        actual=check.infolist()
        if [x.filename for x in actual] != [x['name'] for x in manifest['entries']]:
            raise RuntimeError('Generated ZIP entry order differs from package manifest')
        fields=('date_time','compress_type','compress_size','file_size','flag_bits','create_system','create_version','extract_version','external_attr','internal_attr','extra','comment')
        for info,expected in zip(actual,manifest['entries']):
            for field in fields:
                want=tuple(expected[field]) if field=='date_time' else (bytes.fromhex(expected[field]) if field in ('extra','comment') else expected[field])
                if getattr(info,field)!=want:
                    raise RuntimeError(f'ZIP metadata mismatch for {info.filename}: {field}')
            if f'{info.CRC:08x}'!=expected['CRC']:
                raise RuntimeError(f'ZIP CRC mismatch for {info.filename}')
        if check.comment.decode('utf-8') != manifest['archive_comment']:
            raise RuntimeError('ZIP archive comment mismatch')
    actual_sha1=hashlib.sha1(output.read_bytes()).hexdigest()
    if actual_sha1 != manifest['expected_source_sha1']:
        raise RuntimeError(f'Generated package SHA-1 mismatch: {actual_sha1} != {manifest["expected_source_sha1"]}; check Python/zlib compatibility')
    print(f'Generated {output} ({output.stat().st_size} bytes; {len(payloads)} entries; ZIP metadata and SHA-1 verified)')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o','--output',type=Path,default=DEFAULT_OUTPUT)
    build(parser.parse_args().output)
