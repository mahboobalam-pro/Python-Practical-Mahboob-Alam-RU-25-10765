# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 4
# Question Number: 4.2

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape
from pathlib import Path

folder = Path(__file__).parent
csv_file = folder / "students.csv"
json_file = folder / "cleaned_students.json"
xml_file = folder / "cleaned_students.xml"
html_file = folder / "student_report.html"

records = [
    {"ID": 1, "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Riya", "Branch": "ECE", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Kabir", "Branch": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 4, "Name": "Sara", "Branch": "ME", "Score": 54, "Status": "Pass"},
    {"ID": 5, "Name": "Ishaan", "Branch": "ECE", "Score": 39, "Status": "Fail"},
    {"ID": 6, "Name": "Anaya", "Branch": "CSE", "Score": 67, "Status": "Pass"},
    {"ID": 7, "Name": "Dev", "Branch": "ME", "Score": 81, "Status": "Pass"},
    {"ID": 8, "Name": "Mira", "Branch": "ECE", "Score": 95, "Status": "Pass"},
    {"ID": 9, "Name": "Rehan", "Branch": "CSE", "Score": 43, "Status": "Pass"},
    {"ID": 10, "Name": "Tara", "Branch": "ME", "Score": 28, "Status": "Fail"},
]

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open(csv_file, "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = 40
cleaned = [row for row in data if row["Score"] >= threshold]

groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("SUMMARY BY BRANCH")
for branch, scores in sorted(groups.items()):
    print(f"{branch}: count={len(scores)}, mean={statistics.mean(scores):.2f}, "
          f"min={min(scores):.2f}, max={max(scores):.2f}")

with open(json_file, "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(xml_file, encoding="utf-8", xml_declaration=True)

table_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in cleaned
)
html = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}
th,td{border:1px solid #999;padding:9px;text-align:left}th{background:#e8eef7}
tr:nth-child(even){background:#f5f5f5}</style></head>
<body><h1>Student Score Report</h1><p>Students meeting threshold: 40</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
""" + table_rows + "</table></body></html>"
html_file.write_text(html, encoding="utf-8")

print(f"\nFiltered records (Score >= {threshold}): {len(cleaned)}")
print("Created students.csv, cleaned_students.json, cleaned_students.xml and student_report.html")
