def main():
    name = input("Whats your name? ").strip().title()
    marks = int(input("Enter Marks? "))
    grade=grade_calculator(name,marks)
    print(f"{name} You Got Grade -> {grade}")



def grade_calculator(name,marks):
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