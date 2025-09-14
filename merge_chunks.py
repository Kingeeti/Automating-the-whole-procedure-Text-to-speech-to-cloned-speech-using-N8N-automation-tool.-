import os
from pydub import AudioSegment

INPUT_DIR = "audio_chunks"
OUTPUT_FILE = "audiobook.wav"

files = sorted(
    [f for f in os.listdir(INPUT_DIR) if f.endswith(".wav")],
    key=lambda x: int(x.split("_")[1].split(".")[0])
)

print(f"Found {len(files)} audio chunks.")

audiobook = AudioSegment.from_wav(os.path.join(INPUT_DIR, files[0]))

for f in files[1:]:
    print(f"Merging {f} ...")
    chunk = AudioSegment.from_wav(os.path.join(INPUT_DIR, f))
    audiobook += chunk

audiobook.export(OUTPUT_FILE, format="wav")
print(f"Audiobook saved as {OUTPUT_FILE}")
