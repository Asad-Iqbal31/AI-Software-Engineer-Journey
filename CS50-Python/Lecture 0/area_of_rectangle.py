def main():
    length = int(input("Enter Length: "))
    width = int(input("Enter width: "))

    area = area_of_rectangle(length,width)

    print(area)

def area_of_rectangle(len,wid):
    return len * wid

main()
