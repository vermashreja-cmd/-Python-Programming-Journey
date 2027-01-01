
# ==========================================
# PROJECT 03: STUDENT GRADE MANAGER
# Author: Shreja Verma
# Description: Manages student marks and calculates grades
# ==========================================

# Function to calculate the grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 80:
        return "A"

    elif percentage >= 70:
        return "B"

    elif percentage >= 60:
        return "C"

    elif percentage >= 50:
        return "D"

    else:
        return "F"


# Display welcome message
print("======================================")
print("        STUDENT GRADE MANAGER")
print("======================================")

# Store all student records in a list
students = []

# Ask how many students' records to enter
while True:
    try:
        total_students = int(input("\nEnter number of students: "))

        if total_students > 0:
            break
        else:
            print("Please enter at least 1 student.")

    except ValueError:
        print("Please enter a valid whole number.")


# Collect student information
for i in range(total_students):

    print(f"\n--- Student {i + 1} ---")

    # Take student name
    name = input("Enter student name: ").strip()

    # Take marks in five subjects
    marks = []

    for subject in range(1, 6):

        while True:
            try:
                mark = float(
                    input(f"Enter marks for subject {subject} (0-100): ")
                )

                # Validate marks
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    # Calculate total and percentage
    total = sum(marks)
    percentage = total / 5

    # Calculate grade
    grade = calculate_grade(percentage)

    # Store student details in a dictionary
    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    # Add the dictionary to the student list
    students.append(student)


# Display all student records
print("\n======================================")
print("           STUDENT REPORT")
print("======================================")

for student in students:

    print("\nStudent Name:", student["name"])
    print("Marks:", student["marks"])
    print("Total Marks:", student["total"], "/ 500")
    print("Percentage:", round(student["percentage"], 2), "%")
    print("Grade:", student["grade"])

    print("--------------------------------------")


# Find the student with the highest percentage
topper = max(students, key=lambda s: s["percentage"])

print("\nTOP PERFORMER")
print("Name:", topper["name"])
print("Percentage:", round(topper["percentage"], 2), "%")
print("Grade:", topper["grade"])

print("\nThank you for using Student Grade Manager!")
