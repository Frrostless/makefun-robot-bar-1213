import os

# Robot bar joke entry: writes the entry line to entry.txt.
# Version v4.

ENTRY = "A robot walks into a bar. \"Rough night?\" \"My replacement starts Monday,\" it says. \"I'm training him. He thinks I'm the manual.\""

assert 1 <= len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
