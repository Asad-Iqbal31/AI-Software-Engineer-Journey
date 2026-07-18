"""
Fuel.py 

Author: Asad Iqbal
Lecture: 3
Course: CS50 Python
Problem Set: 3
"""
def main():
    percentage = get_fraction("Fraction: ")
    if percentage >= 99 or percentage <= 1:
        fuel_level = check_fuel(percentage)
        print(fuel_level)
    else:
        print(f"{percentage}%")



def get_fraction(prompt):
    while True:
        try:
            fraction = input(prompt)
            x,y = fraction.split("/")
            x = int(x)
            y = int(y)
        except ValueError:
            pass
        else:
            if y >= x and y > 0 and x >= 0:
                percentage  = round(x/y * 100 )
                return int(percentage)
            

def check_fuel(percentage):
    if percentage >= 99:
        return "F"
    elif percentage <= 1:
        return "E"
    

main()