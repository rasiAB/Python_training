# Student Performance Management System
# This program takes student details, calculates grades and saves the records.

import csv
from array import array


# Subject names are stored in a tuple
subjects = ("English", "Maths", "Science")

# for student details
students = []


# Function to calculate the grade
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


# Function to show a message according to the grade
def show_grade(grade):
    match grade:
        case "A":
            print("Excellent work!")
        case "B":
            print("Very good!")
        case "C":
            print("Good. Keep practising!")
        case "D":
            print("You passed.")
        case "F":
            print("You need to improve.")


# Add student records
choice = "yes"
while choice == "yes":
    name = input("\nEnter student name: ").strip().title()
    roll_no = int(input("Enter roll number: "))

    marks = []

    # Enter marks for each subject
    for subject in subjects:
        mark = float(input("Enter marks for " + subject + ": "))

        while mark < 0 or mark > 100:
            print("Marks must be between 0 and 100.")
            mark = float(input("Enter marks again: "))

        marks.append(mark)

    total = sum(marks)
    average = round(total / len(marks), 2)#Returns the number of elements in a list.
    grade = calculate_grade(average)

    # Store one student details ina dict
    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    students.append(student)#added in that empty list

    print("\nStudent record added.")
    print("Name:", student["name"])
    print("Total marks:", student["total"])
    print("Average:", student["average"])
    print("Grade:", student["grade"])
    show_grade(grade)

    choice = input("\nDo you want to add another student? (yes/no): ").lower()


# Display all student records
print("\n--- All Student Records ---")

for student in students:
    print("\nName:", student.get("name"))
    print("Roll number:", student.get("roll_no"))
    print("Marks:", student.get("marks"))
    print("Total:", student.get("total"))
    print("Average:", student.get("average"))
    print("Grade:", student.get("grade"))


# Search for a student using roll number
search_roll = input("\nEnter roll number to search: ")
found = False

for student in students:
    if str(student["roll_no"]) == search_roll:
        found = True
        print("\nStudent found:", student["name"])

        # Access marks from the student's marks list
        for i in range(len(subjects)):
            print(subjects[i], ":", student["marks"][i])

        print("Grade:", student["grade"])
        break

if found == False:
    print("Student not found.")


#  list operations on the first student's marks
if len(students) > 0:
    first_marks = students[0]["marks"]

    print("\nFirst student's highest mark:", max(first_marks))
    print("First student's lowest mark:", min(first_marks))

    # Show the marks in order without changing the original list
    print("Marks in ascending order:", sorted(first_marks))

# Tuple operations
print("\nSubjects:", subjects)
print("Number of subjects:", len(subjects))
print("Maths is at position:", subjects.index("Maths"))


# Dictionary operations
if len(students) > 0:
    print("\nFirst student's details:")
    for key, value in students[0].items():
        print(key, ":", value)


# Set stores each grade only once
grades = set()

for student in students:
    grades.add(student["grade"])

print("\nGrades given:", grades)


# Array store the first student's marks
if len(students) > 0:
    marks_array = array("f", students[0]["marks"])
    print("Marks stored in an array:", marks_array)


# Iterator - an object that allows to access elements one at a time.
print("\nSubjects:")
subject_iterator = iter(subjects)

for subject in subject_iterator:
    print(subject)

# Exception handling for marks input
try:
    check_mark = float(input("\nEnter a mark to check: "))

    if 0 <= check_mark <= 100:
        print("Valid mark.")
    else:
        print("Marks must be between 0 and 100.")

except ValueError:
    print("Please enter a number.")


# Save the student records in a CSV file
try:
    with open("student_records.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Roll Number", "Marks", "Total", "Average", "Grade"])

        for student in students:
            writer.writerow([
                student["name"],
                student["roll_no"],
                student["marks"],
                student["total"],
                student["average"],
                student["grade"]
            ])

    print("\nStudent records saved in student_records.csv")

    # Read the records from the CSV file
    with open("student_records.csv", "r", newline="") as file:
        reader = csv.reader(file)

        print("\nRecords in the CSV file:")
        for row in reader:
            print(row)

except OSError:
    print("There was a problem with the CSV file.")
