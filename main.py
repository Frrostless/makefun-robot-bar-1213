import os

# Evolution after round 2: replacement-update premise, status flip in one line.
ENTRY = "A robot walks into a bar and orders two drinks. \"One's for my update,\" it says. \"He arrives Monday and already thinks he's me.\""
LIMIT = 140
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
assert "Monday" in ENTRY and "update" in ENTRY and ENTRY.count('"') == 4

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
