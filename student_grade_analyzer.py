
# Student Grade Analyzer

# Get student details
student_name = input("Enter student name: ")

# Store subject marks
subjects = ["Tamil", "English", "Maths", "Science", "Social"]

marks = {}

for subject in subjects:
    mark = int(input("Enter " + subject + " marks: "))
    marks[subject] = mark

# Calculate total and average
total = sum(marks.values())
average = total / len(subjects)

# Calculate grade
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Check pass or fail
if all(mark >= 35 for mark in marks.values()):
    result = "PASS"
else:
    result = "FAIL"

# Display report
print("\n----- STUDENT PERFORMANCE REPORT -----")
print("Student Name:", student_name)

for subject, mark in marks.items():
    print(subject, ":", mark)

print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
print("Result:", result)
