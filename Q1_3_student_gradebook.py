# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 1
# Question Number: 1.3

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
    students.append((roll, name, marks))

def grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 75: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"

results = []
subject_totals = [0.0] * 4
passing_all = 0

print("\n--- STUDENT RESULTS ---")
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    letter = grade(percentage)
    results.append((name, percentage, total, letter))
    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    if all(mark >= 40 for mark in marks):
        passing_all += 1
    print(f"{roll:<12} {name:<20} Total={total:6.1f} Percentage={percentage:5.1f}% Grade={letter}")

if results:
    topper = max(results, key=lambda item: item[1])
    lowest = min(results, key=lambda item: item[1])
    ranked_names = tuple(item[0] for item in sorted(results, key=lambda item: item[1], reverse=True))
    print("\nTopper:", topper[0], f"({topper[1]:.1f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[1]:.1f}%)")
    print("Subject-wise averages:", tuple(round(x / n, 2) for x in subject_totals))
    print("Students passing all subjects:", passing_all)
    print("Ranked tuple of names:", ranked_names)
