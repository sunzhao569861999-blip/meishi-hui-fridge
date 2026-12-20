import os
# 美食汇 · 冰箱: a refrigerator complains at 2 AM
# Revised: triple list (secrets/dignity/diet) gives the complaint a rhythm.
line = "It's 2 AM, Greg, and you're in your underwear staring into me again — I keep leftovers cold, not secrets, dignity, or that diet."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
