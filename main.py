import os
# 美食汇 · 冰箱: a refrigerator complains at 2 AM
line = "It's 2 AM and you're staring into me in your underwear again — I preserve leftovers, Greg, not your dignity or your diet."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
