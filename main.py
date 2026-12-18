import os

# A mock ruling plus a dessert penalty gives everyone an exit ramp.
line = (
    "Motion carried: we are all wrong, lunch is at one, and anyone "
    "replying after this owes the group dessert."
)

assert len(line.split()) <= 25, len(line.split())
assert 1 <= len(line) <= 280, len(line)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
