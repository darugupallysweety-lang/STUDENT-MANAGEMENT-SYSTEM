def calculate_grade(marks):
    if marks >=90:
        return "A Grade"
    elif marks >=75:
        return "B Grade"
    elif marks >=60:
        return "C Grade"
    elif marks >=35:
        return "Pass"
    else:
        return "Fail"
name = input("Enter Student Name: ")
marks = int(input("Enter Marks: "))
print("\n------ Student Result ---")
print("Name:", name)
print("Marks:", marks)
print("Grade:", calculate_grade(marks))