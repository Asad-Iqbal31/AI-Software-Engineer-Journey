def main():
    x = int(input("Enter x? "))

    d = is_even(x)

    if(d):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    return n%2==0

main()


