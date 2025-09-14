import fitz  # PyMuPDF
import sys
import os

if len(sys.argv) < 2:
    print("Usage: python extract_text.py <pdf_path>")
    sys.exit(1)

pdf_path = sys.argv[1]
if not os.path.exists(pdf_path):
    print(f"ERROR: PDF not found -> {pdf_path}")
    sys.exit(1)

doc = fitz.open(pdf_path)

# Output file name same as PDF but with _text.txt
base_name = os.path.splitext(os.path.basename(pdf_path))[0]
output_file = f"{base_name}_text.txt"

full_text = ""
for page_num, page in enumerate(doc, start=1):
    text = page.get_text("text")
    full_text += f"\n--- Page {page_num} ---\n{text}"

with open(output_file, "w", encoding="utf-8") as f:
    f.write(full_text)

print(f"Extraction completed. Saved as {output_file}")
