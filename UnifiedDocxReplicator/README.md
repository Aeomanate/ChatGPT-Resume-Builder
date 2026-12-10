# Resume DOCX generator

Run with Python 3.10+ (standard library only):

```sh
python3 generate_resume.py --output reconstructed.docx
```

The generator reads `definitions/content.json`, `definitions/document_structure.json`, the formatting/package XML trees, the ZIP manifest, and four separate Nunito Sans font assets. It serializes OOXML and builds the ZIP package in the recorded entry order and metadata, then checks the expected SHA-1. It does not open, copy, embed, or restore the original DOCX. Byte identity is verified with Python 3.13.5 / zlib 1.3.1; other zlib versions may produce a different DEFLATE stream and will be rejected by the SHA-1 guard.

To verify against the canonical source file:

```sh
python3 verify.py --original /path/to/original.docx --generated reconstructed.docx
```

`definitions/` contains structured JSON data, not a DOCX or ZIP payload. The four `.ttf` files are the original embedded font resources required by the document.
