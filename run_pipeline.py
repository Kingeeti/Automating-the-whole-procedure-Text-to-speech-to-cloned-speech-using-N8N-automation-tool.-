import sys
import subprocess
import os
import io
def main():
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
    if len(sys.argv) < 3:
        print("Usage: python run_pipeline.py <pdf_path> <voice_sample.wav>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    voice_sample = sys.argv[2]

    base_name = os.path.splitext(os.path.basename(pdf_path))[0]
    text_file = f"{base_name}_text.txt"
    cleaned_file = f"{base_name}_cleaned.txt"

    print(f"Processing PDF: {pdf_path}")
    text_file = os.path.splitext(os.path.basename(pdf_path))[0] + "_text.txt"
    subprocess.run(["python", "extract_text.py", pdf_path], check=True)
    subprocess.run(["python", "clean_text.py", text_file], check=True)
    subprocess.run(["python", "split_text.py", cleaned_file], check=True)
    subprocess.run(["python", "audiobook_generate_coqui.py", voice_sample], check=True)
    subprocess.run(["python", "merge_chunks.py"], check=True)

if __name__ == "__main__":
    main()
