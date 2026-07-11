def main():
    height = float(input("Enter height (meters): "))
    weight = float(input("Enter weight (kg): "))

    bmi = bmi_calculator(height,weight)

    print(round(bmi,2))


def bmi_calculator(height,weight):
    return weight/ (height ** 2)


main()