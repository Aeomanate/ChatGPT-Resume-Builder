#!/usr/bin/env python3
import argparse,hashlib,json,subprocess,zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description='Compare a generated DOCX with its canonical source.')
parser.add_argument('--original',type=Path,default=ROOT/'original/source.docx')
parser.add_argument('--generated',type=Path,default=ROOT/'generated/reconstructed.docx')
parser.add_argument('--report',type=Path,default=ROOT/'verification.json')
args=parser.parse_args()
A=args.original; B=args.generated
W={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def sig(e):
 if e is None:return None
 return (e.tag,tuple(e.attrib.items()),e.text,e.tail,tuple(sig(c) for c in list(e)))
def ptext(p):
 out=[]
 for e in p.iter():
  if e.tag=='{'+W['w']+'}t':out.append(e.text or '')
  elif e.tag=='{'+W['w']+'}tab':out.append('\t')
  elif e.tag=='{'+W['w']+'}br':out.append('\n')
 return ''.join(out)
def sha(p):return hashlib.sha1(p.read_bytes()).hexdigest()
checks={}
with zipfile.ZipFile(A) as za,zipfile.ZipFile(B) as zb:
 na=za.namelist(); nb=zb.namelist()
 checks['ZIP entry order/names exact']=na==nb
 metadata=[]; part_bytes=[]
 for n in na:
  ia=za.getinfo(n); ib=zb.getinfo(n)
  fields=('date_time','compress_type','compress_size','file_size','CRC','flag_bits','create_system','create_version','extract_version','external_attr','internal_attr','extra','comment')
  metadata.append(all(getattr(ia,k)==getattr(ib,k) for k in fields))
  part_bytes.append(za.read(n)==zb.read(n))
 checks['ZIP entry metadata exact']=all(metadata)
 checks['All uncompressed package parts exact']=all(part_bytes)
 for n in na:
  if n.endswith(('.xml','.rels')):checks[f'XML bytes: {n}']=za.read(n)==zb.read(n)
 da=ET.fromstring(za.read('word/document.xml')); db=ET.fromstring(zb.read('word/document.xml'))
 bodya=da.find('w:body',W); bodyb=db.find('w:body',W)
 pa=bodya.findall('w:p',W); pb=bodyb.findall('w:p',W)
 checks['Extracted text exact']=[ptext(p) for p in pa]==[ptext(p) for p in pb]
 checks['Paragraph sequence exact']=[ptext(p) for p in pa]==[ptext(p) for p in pb]
 checks['Paragraph properties exact']=[sig(p.find('w:pPr',W)) for p in pa]==[sig(p.find('w:pPr',W)) for p in pb]
 def runprops(p):return [(ptext(r),sig(r.find('w:rPr',W))) for r in p.findall('.//w:r',W)]
 checks['Run properties exact']=[runprops(p) for p in pa]==[runprops(p) for p in pb]
 checks['Numbering definitions exact']=za.read('word/numbering.xml')==zb.read('word/numbering.xml')
 checks['Styles exact']=za.read('word/styles.xml')==zb.read('word/styles.xml')
 checks['Relationships exact']=all(za.read(n)==zb.read(n) for n in na if n.endswith('.rels'))
 checks['Embedded resources exact']=all(za.read(n)==zb.read(n) for n in na if n.startswith('word/fonts/') or n=='word/theme/theme1.xml')
 list_ps=[p for p in pa if p.find('w:pPr/w:numPr',W) is not None]
 num_ids={x.attrib.get('{'+W['w']+'}val') for p in list_ps for x in p.findall('w:pPr/w:numPr/w:numId',W)}
 summary={
  'paragraphs':len(pa),'runs':len(da.findall('.//w:r',W)),'hyperlinks':len(da.findall('.//w:hyperlink',W)),
  'list_paragraphs':len(list_ps),'list_numIds':sorted(x for x in num_ids if x),
  'numbering_abstractNum':len(ET.fromstring(za.read('word/numbering.xml')).findall('w:abstractNum',W)),
  'numbering_num':len(ET.fromstring(za.read('word/numbering.xml')).findall('w:num',W)),
  'styles':len(ET.fromstring(za.read('word/styles.xml')).findall('w:style',W)),
  'drawings':len(da.findall('.//w:drawing',W)),'pictures':len(da.findall('.//w:pict',W)),'tables':len(da.findall('.//w:tbl',W)),
  'section':{k.split('}')[-1]:v for k,v in bodya.find('w:sectPr/w:pgSz',W).attrib.items()},
  'margins':{k.split('}')[-1]:v for k,v in bodya.find('w:sectPr/w:pgMar',W).attrib.items()},
  'zip_entries':len(na),'sha1_original':sha(A),'sha1_generated':sha(B),
  'cmp':subprocess.run(['cmp','-s',str(A),str(B)]).returncode==0,
 }
checks['SHA-1 exact']=summary['sha1_original']==summary['sha1_generated']
checks['Binary cmp exact']=summary['cmp']
report={'checks':checks,'summary':summary,'all_passed':all(checks.values())}
args.report.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(report,indent=2,ensure_ascii=False))
if not report['all_passed']:raise SystemExit(1)
