# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics


def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"


n = int(input("Number of students: "))
students = []
for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = int(input("Roll no: "))
    name = input("Name: ").strip()
    marks = tuple(float(input(f"Marks in subject {s + 1} (out of 100): ")) for s in range(4))
    students.append((roll, name, marks))
students = tuple(students)           # nested tuple of tuples

results = []
print(f"\n{'Roll':<6}{'Name':<15}{'Total':>8}{'Percent':>10}{'Grade':>7}")
print("-" * 46)
for roll, name, (m1, m2, m3, m4) in students:      # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    g = grade(pct)
    results.append((roll, name, total, pct, g))
    print(f"{roll:<6}{name:<15}{total:>8.1f}{pct:>9.2f}%{g:>7}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nTopper : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest : {lowest[1]} ({lowest[3]:.2f}%)")

print("\nSubject-wise averages:")
for s in range(4):
    avg = sum(st[2][s] for st in students) / n
    print(f"  Subject {s + 1}: {avg:.2f}")

passed_all = sum(1 for st in students if all(m >= 40 for m in st[2]))
print(f"\nStudents passing all subjects: {passed_all}")

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("Ranked names:", ranked)
