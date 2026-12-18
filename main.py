import os

line = "Aunt Rosa just added Father Miguel. Grace is in five minutes; confessions in alphabetical order, starting with whoever types next."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
