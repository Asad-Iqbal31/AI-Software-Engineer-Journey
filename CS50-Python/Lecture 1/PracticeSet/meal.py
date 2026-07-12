def main():
    time = input("What time it is? ")
    hours = convert(time)

    if 7 <= hours <= 8:
        print("breakfast time")
    elif 12 <= hours <= 13:
        print("lunch time")
    elif 18 <= hours <= 19:
        print("Dinner time")

def convert(time):
    hour,min = time.split(":")
    hour = float(hour)
    min = float(min)
    min = min/60

    return hour + min 



if __name__ == "__main__":
    main()