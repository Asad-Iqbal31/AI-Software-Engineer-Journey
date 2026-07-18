MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]


def main():
    convert_date()


def convert_date():
    while True:
        try:
            date =  input("Date: ")
            if date.count("/") == 2:
                month,day,year = date.split("/")
                month,day,year = int(month),int(day),int(year)
                if 0 < month <=12 and 0 < day <= 31:
                    print(f"{year}-{month:02}-{day:02}")
                    break
            else:
                month,day,year = date.split(" ")
                if day.count(",")  == 0:
                    continue
                month = month.title()
                day = day.replace(",","")
                if month in MONTHS:
                    month,day,year = int(MONTHS.index(month) + 1),int(day),int(year)
                    if day <= 31:
                        print(f"{year}-{month:02}-{day:02}")
                        break
        except ValueError:
            pass


main()