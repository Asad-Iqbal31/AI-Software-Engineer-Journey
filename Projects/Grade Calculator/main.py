def main():
    name = input("Whats your name? ").strip().title()
    marks = int(input("Enter Marks? "))
    grade=grade_calculator(marks)
    
    if grade == 'A':
        print(f"Excellent, {name}!")
    elif grade == 'B':
        print(f"Very Good, {name}!")
    elif grade == 'C':
        print(f"Good, {name}")
    elif grade == "D":
        print(f"Needs Improvement, {name}!")
    else:
        print(f"You are Fail, {name}!")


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


main()