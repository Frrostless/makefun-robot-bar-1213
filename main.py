import os

# Robot bar joke entry: writes the entry line to entry.txt.
# Version v1.

ENTRY = "A robot walks into a bar to forget its ex. \"You can't delete her,\" says the bartender. \"I know,\" says the robot. \"She has admin rights.\""

assert 1 <= len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
