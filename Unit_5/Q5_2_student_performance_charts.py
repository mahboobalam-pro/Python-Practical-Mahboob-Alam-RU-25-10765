# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 5
# Question Number: 5.2

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

students = [
    ["Aarav", 85, 78, 92, 88, 81],
    ["Riya", 92, 89, 95, 90, 94],
    ["Kabir", 65, 70, 68, 72, 66],
    ["Sara", 48, 55, 52, 60, 50],
    ["Ishaan", 35, 42, 38, 40, 45],
    ["Anaya", 88, 91, 86, 90, 87],
    ["Dev", 74, 69, 77, 73, 71],
    ["Mira", 96, 94, 98, 93, 97],
    ["Rehan", 58, 62, 55, 60, 57],
    ["Tara", 81, 84, 79, 85, 82],
    ["Vihaan", 67, 72, 70, 68, 75],
    ["Aisha", 90, 87, 91, 89, 93],
    ["Arjun", 42, 48, 45, 50, 46],
    ["Nisha", 77, 80, 75, 78, 79],
    ["Zoya", 53, 57, 60, 55, 59],
    ["Manav", 86, 83, 88, 84, 87],
    ["Diya", 69, 65, 72, 70, 68],
    ["Karan", 31, 36, 40, 35, 38],
    ["Ira", 94, 96, 92, 95, 93],
    ["Neil", 60, 58, 63, 61, 65],
]
columns = ["Name", "Python", "Maths", "DBMS", "English", "Computer_Networks"]
df = pd.DataFrame(students, columns=columns)
subjects = columns[1:]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
output_dir = Path(__file__).parent

print("Subject averages:")
print(averages.round(2))
print("\nGrade distribution:")
print(grade_counts)
print("\nStudent results:")
print(df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))

# (a) Grouped/colored bar chart comparing subject averages.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(output_dir / "subject_averages.png", dpi=300)
plt.close(fig)

# (b) Pie chart showing grade distribution with the largest slice exploded.
fig, ax = plt.subplots(figsize=(7, 6))
explode = [0.10 if value == grade_counts.max() and value > 0 else 0 for value in grade_counts.values]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       startangle=90, explode=explode)
ax.set_title("Grade Distribution")
ax.legend(grade_counts.index, title="Grades", loc="best")
fig.tight_layout()
fig.savefig(output_dir / "grade_distribution.png", dpi=300)
plt.close(fig)

# (c) Histogram of overall percentages.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Overall percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(output_dir / "percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv(output_dir / "student_performance.csv", index=False)
print("\nSaved three high-resolution PNG charts and student_performance.csv.")
