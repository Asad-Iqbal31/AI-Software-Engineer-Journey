import string
"""
Student Grade Manager

Author: Asad Iqbal
Lecture: 3
Course: CS50 Python
"""

def main():
    while True:
        name = input("Whats your name? ").strip().title()
        marks = get_marks("Enter Marks: ")
        grade=grade_calculator(marks)

        print(f"Hello {name}!")
        print()
        print("Marks :", marks)
        print("Grade :", grade)

        check_again = input("Do you want to enter another student? (y/n):").lower()
        if check_again != 'y':
            break



def grade_calculator(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
       return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"


def get_marks(prompt):
    while True:
        try:
            marks = int(input(prompt))
            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100.")
                continue
        except ValueError:
            print("Invalid input! Please enter a number.")
        else:
            return marks
main()