# Count the number of Student
numofStudents = int(input("Enter total students: "))

# Data Storage
studentData = []

# inserting data
for i in range(numofStudents):
    print(f"\nEnter the Data of Student {i+1}")

    name = input("Name:: ")
    roll_no = int(input("Roll Number:: "))
    marks = int(input("Marks:: "))

    # grading system
    if marks > 95:
        grades = "A"
    elif marks > 80:
        grades = "B"
    elif marks > 60:
        grades = "C"
    elif marks >= 33:
        grades = "D"
    else:
        grades = "F"

    students = {
        "name": name,
        "roll_no": roll_no,  # ✅ fixed
        "marks": marks,  # ✅ added
        "grades": grades,
    }

    studentData.append(students)


# printing all students
print("\nAll Students Data:\n")

for s in studentData:
    print(
        f"{s['name']} - Roll Number: {s['roll_no']} - Marks: {s['marks']} - Grades: {s['grades']}"
    )

# Passed students
print("\n Students who are Passed:")
for s in studentData:
    if s["marks"] >= 33:
        print(f"{s['name']} - Marks:{s['marks']}")
