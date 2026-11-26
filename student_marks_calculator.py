
# Student Marks Calculator with Grade System
# Beginner Python Project

print("================================")
print("     STUDENT MARKS CALCULATOR")
print("================================")

# Student ka naam
name = input("Enter student name: ")

# Subjects ki list
subjects = [
    "English",
    "Python",
    "C Programming",
    "Mathematics",
    "Statistics"
]

total = 0
all_pass = True
valid_marks = True

# Har subject ke marks lena
for subject in subjects:

    marks = int(input("Enter marks in " + subject + ": "))

    # Marks validation
    if marks < 0 or marks > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        valid_marks = False
        break

    total = total + marks

    # Subject mein fail hone par
    if marks < 35:
        all_pass = False

# Result calculate karna
if valid_marks:

    percentage = (total / 500) * 100

    # Grade calculate karna
    if not all_pass:
        grade = "F"
        result = "FAIL"

    else:
        result = "PASS"

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "E"

    # Student result display
    print("\n================================")
    print("         STUDENT RESULT")
    print("================================")

    print("Student Name:", name)
    print("Total Marks:", total, "/ 500")
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)
    print("Result:", result)

    print("================================")
    print("       THANK YOU!")
    print("================================")

else:
    print("Result cannot be calculated due to invalid marks.")
  
