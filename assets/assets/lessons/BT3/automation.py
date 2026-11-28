# Automation: create, rename and organize files with a script
import os
import re
from datetime import date

folder = "reports"
os.makedirs(folder, exist_ok=True)
for old in os.listdir(folder):              # start clean
    os.remove(os.path.join(folder, old))

for name in ["Math Report.TXT", "physics notes.txt", "Final  Exam.txt"]:
    with open(os.path.join(folder, name), "w") as f:
        f.write("sample content")

# Rename to a clean standard: date, lowercase, underscores
today = date.today().isoformat()
for name in sorted(os.listdir(folder)):
    base, ext = os.path.splitext(name)
    clean = re.sub(r"\s+", "_", base.strip().lower())
    new_name = f"{today}_{clean}{ext.lower()}"
    os.rename(os.path.join(folder, name), os.path.join(folder, new_name))
    print(name.ljust(20), "->", new_name)
