def main():
    PI = 3.1415
    r = float(input("What is radius? "))

    area = area_of_circle(PI,r)

    print(f'{area:.2f}')


def area_of_circle(PI,r):
    return PI * ( r**2 )

main()