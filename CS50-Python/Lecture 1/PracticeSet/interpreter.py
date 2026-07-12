expression = input("Expression: ")
x,y,z = expression.split(" ")
x = int(x)
z = int(z)


if y == "+":
    print(f"{float(x+z):.1f}")
elif y == "-":
    print(f"{float(x-z):.1f}")
elif y == "*":
    print(f"{float(x*z):.1f}")
elif y == '/':
    if z == 0:
        print('cannot be divided by zero.')
    else:
        print(f"{float(x/z):.1f}")
else:
    print("Invalid Operator!")
