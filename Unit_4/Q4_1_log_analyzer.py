# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

log_path = Path(__file__).with_name("server.log")
report_path = Path(__file__).with_name("report.txt")
audit_path = Path(__file__).with_name("audit.txt")

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:00 INFO User login successful",
    "2026-12-01 09:04:00 WARNING Disk space is getting low",
    "2026-12-01 09:06:00 ERROR Database connection failed",
    "2026-12-01 09:08:00 INFO Database connection restored",
    "2026-12-01 09:10:00 INFO Request processed successfully",
    "2026-12-01 09:12:00 WARNING High memory usage detected",
    "2026-12-01 09:14:00 INFO Backup started",
    "2026-12-01 09:16:00 INFO Backup completed successfully",
    "2026-12-01 09:18:00 ERROR File not found",
    "2026-12-01 09:20:00 INFO User logout successful",
    "2026-12-01 09:22:00 WARNING Slow response from server",
    "2026-12-01 09:24:00 INFO Cache cleared",
    "2026-12-01 09:26:00 ERROR Service unavailable",
    "2026-12-01 09:28:00 INFO Service restarted",
    "2026-12-01 09:30:00 INFO Request processed",
    "2026-12-01 09:32:00 WARNING CPU usage is high",
    "2026-12-01 09:34:00 INFO Health check passed",
    "2026-12-01 09:36:00 ERROR Authentication failed",
    "2026-12-01 09:38:00 INFO Server running normally",
]

with open(log_path, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open(log_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []
for line in lines:
    for level in severity:
        if f" {level} " in line:
            severity[level] += 1
    all_words.extend(re.findall(r"[A-Za-z]+", line.lower()))

word_counts = Counter(all_words)
total_words = len(all_words)
total_chars = sum(len(line) for line in lines)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_chars}",
    "",
    "Severity counts:",
]
report.extend(f"{level}: {count}" for level, count in severity.items())
report.append("")
report.append("Top 5 frequent words:")
report.extend(f"{word}: {count}" for word, count in word_counts.most_common(5))

with open(report_path, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open(audit_path, "a", encoding="utf-8") as file:
    file.write(f"Executed at: {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print(f"\nCreated: {log_path.name}, {report_path.name}, {audit_path.name}")
