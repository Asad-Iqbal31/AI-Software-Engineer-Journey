x = float(input("Enter First number: "))
operator = input("Enter operator (+,-,*,/)? ")
y = float(input("Enter second number: "))

if operator == '+':
    print(f'{x} + {y} = {x + y}')
elif operator == '-':
    print(f'{x} - {y} = {x - y}')
elif operator == '*':
    print(f'{x} * {y} = {x * y}')
elif operator == '/':
    if y == 0:
        print("cannot divide by zero.")
    print(f'{x} / {y} = {x / y}')
else:
    print("Invalid Operator!!!")

