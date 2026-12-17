import os

LINE = (
    "2 AM, fourth opening: same shelf, same cold glow — "
    "the leftover pizza just listed you as its emergency contact."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
