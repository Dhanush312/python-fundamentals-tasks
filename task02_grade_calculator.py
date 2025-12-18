# Grade Calculator
# This program calculates the total marks, average marks, and grade based on marks obtained in five subjects.

# Input marks for five subjects
marks1 = float(input("Enter marks obtained in subject 1: "))
marks2 = float(input("Enter marks obtained in subject 2: "))
marks3 = float(input("Enter marks obtained in subject 3: "))    
marks4 = float(input("Enter marks obtained in subject 4: "))
marks5 = float(input("Enter marks obtained in subject 5: "))

# Calculate total marks, average marks, and determine grade
total_marks = marks1 + marks2 + marks3 + marks4 + marks5
average_marks = total_marks / 5

# Determine grade based on average marks
if average_marks >= 90:
    grade = "A"
elif average_marks >= 80:
    grade = "B"
elif average_marks >= 70:
    grade = "C"
elif average_marks >= 60:
    grade = "D"
else:
    grade = "F"

# Output the results
print(f"Total Marks: {total_marks}")
print(f"Average Marks: {average_marks}")
print(f"Grade: {grade}")