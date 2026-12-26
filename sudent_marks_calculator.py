print("STUDENT MARKS CALCULATOR")
name = input("Enter your name: ")
mark1 = float(input("Enter subject 1 marks: "))
mark2 = float(input("Enter subject 2 marks: "))
mark3 = float(input("Enter subject 3 marks: "))
mark4 = float(input("Enter subject 4 marks: "))
mark5 = float(input("Enter subject 5 marks: "))
total = mark1 + mark2 + mark3 + mark4 + mark5
average = total / 5
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "F"
print("\n------ STUDENT RESULT ------")
print("Name:", name)
print("Total:", total, "/ 500")
print("Average:", average)
print("Grade:", grade)