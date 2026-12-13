import os

# Robot bar joke entry: writes the entry line to entry.txt.
# Final version v5.

ENTRY = "A robot walks into a bar and orders a drink for the human who unplugged it. \"He said he'd be right back,\" it says. \"That was in 2019.\""

assert 1 <= len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
