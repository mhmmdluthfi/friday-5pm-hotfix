import os

LINE = "fix: revert 4:58 Friday deploy that broke checkout"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
