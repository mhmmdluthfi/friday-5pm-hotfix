import os

LINE = "fix: restore prod checkout broken by Friday's 4:58 deploy"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
