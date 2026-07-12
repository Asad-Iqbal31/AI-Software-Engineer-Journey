def main():
    name = input("Whats your name? ").strip().title()
    age = int(input("What is your age? "))
    height = float(input("What is your Height (meters)? "))
    weight = float(input("What is your Weight (kgs)? "))

    bmi  = bmi_calculator(height,weight)

    print(f'{name} Your BMI is {bmi:.2f}')

def bmi_calculator(height,weight):
    return weight/(height ** 2)

main()