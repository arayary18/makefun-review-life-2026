import os

ENTRY = "One mosquito reviewed my 2026 nightly and kept returning: my most loyal critic."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
