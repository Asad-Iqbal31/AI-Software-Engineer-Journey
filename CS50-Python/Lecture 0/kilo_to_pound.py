def main():
    kilograms = int(input("Enter weight in kilograms: "))

    p = pounds(kilograms)

    print(p)


def pounds(kilo):
    return kilo * 2.205

main()