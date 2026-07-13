students = {}

for i in range(3):
    name = input("Student name:")
    grade = int(input("Grade:"))
    students[name] = grade

print("\nResults:")

for name, grade in students.items():
    print(name, ":", grade)
