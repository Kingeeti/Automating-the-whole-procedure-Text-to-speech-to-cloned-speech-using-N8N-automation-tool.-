import re
import sys
import os

if len(sys.argv) < 2:
    print("Usage: python clean_text.py <input_text_file>")
    sys.exit(1)

input_file = sys.argv[1]
if not os.path.exists(input_file):
    print(f"ERROR: {input_file} not found.")
    sys.exit(1)

base_name = os.path.splitext(os.path.basename(input_file))[0].replace("_text", "")
output_file = f"{base_name}_cleaned.txt"

with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()

print(f"Original text length: {len(text)} characters")

text = re.sub(r"--- Page \d+ ---", "", text)
text = re.sub(r"\n{2,}", "\n", text).strip()

with open(output_file, "w", encoding="utf-8") as f:
    f.write(text)

print(f"Cleaning complete. Saved as {output_file}")
print(f"Cleaned text length: {len(text)} characters")
