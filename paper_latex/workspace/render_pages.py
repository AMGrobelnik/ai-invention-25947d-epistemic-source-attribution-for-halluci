import fitz
import sys
from pathlib import Path

pdf_path = Path("paper.pdf")
doc = fitz.open(str(pdf_path))
out_dir = Path("pages")
out_dir.mkdir(exist_ok=True)

for i, page in enumerate(doc):
    mat = fitz.Matrix(150/72, 150/72)
    pix = page.get_pixmap(matrix=mat)
    out = out_dir / f"page_{i+1:02d}.png"
    pix.save(str(out))
    print(f"Saved {out}")

print(f"Total pages: {len(doc)}")
