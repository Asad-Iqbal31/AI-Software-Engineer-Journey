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


month = input("month: ").title()

if month in MONTHS:
    print(MONTHS.index("September")+ 1)