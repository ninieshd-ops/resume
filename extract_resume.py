from pathlib import Path
import sys

pdf_path = r"C:\Users\Lenovo\Downloads\Resume.pdf"
p = Path(pdf_path)
print("exists", p.exists(), "size", p.stat().st_size if p.exists() else None)
if not p.exists():
    sys.exit(0)

try:
    import pypdf
except Exception as e:
    print("pypdf import error", repr(e))
    sys.exit(0)

reader = pypdf.PdfReader(str(p))
print("pages", len(reader.pages))
for i, page in enumerate(reader.pages):
    text = page.extract_text() or ""
    print(f"--- PAGE {i+1} ---")
    print(text[:5000])
    print()
