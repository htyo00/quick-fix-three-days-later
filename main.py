import os

LINE = "✅ Quick fix done in just three days: I removed the bug, the feature it lived in, and — for eleven exciting minutes — production itself."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
