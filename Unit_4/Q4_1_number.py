# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator
import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

# --- 1. Generate sample log (write mode) ---
random.seed(7)
messages = {
    "INFO": ["User login successful", "Request processed successfully", "Cache refreshed", "Backup completed"],
    "WARNING": ["Disk usage high", "Slow response detected", "Memory usage high"],
    "ERROR": ["Database connection failed", "Request timeout", "Disk write failed"],
}
t = datetime(2026, 12, 1, 8, 0, 0)
with open(LOG, "w") as f:
    for _ in range(25):
        level = random.choices(list(messages), weights=[6, 3, 2])[0]
        f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(messages[level])}\n")
        t += timedelta(minutes=random.randint(1, 30))

# --- 2. Parse log (read mode) ---
lines = words = chars = 0
levels = Counter()
word_counter = Counter()
with open(LOG, "r") as f:
    for line in f:
        lines += 1
        words += len(line.split())
        chars += len(line)
        parts = line.split(maxsplit=3)
        levels[parts[2]] += 1
        word_counter.update(re.findall(r"[a-z]+", parts[3].lower()))
top5 = word_counter.most_common(5)

# --- 3. Write report ---
with open(REPORT, "w") as f:
    f.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
    f.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
    f.write("Severity counts:\n")
    for lv in ("INFO", "WARNING", "ERROR"):
        f.write(f"  {lv:<8}: {levels[lv]}\n")
    f.write("\nTop 5 frequent words (messages):\n")
    for w, c in top5:
        f.write(f"  {w:<12}: {c}\n")

# --- 4. Append audit (append mode) ---
with open(AUDIT, "a") as f:
    f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open(REPORT).read())
print("Files created: server.log, report.txt, audit.txt")
