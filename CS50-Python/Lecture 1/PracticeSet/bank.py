greeting =input("Greeting: ").lower().strip()


if greeting.count("hello") >= 1:
    print("$0")
elif greeting.startswith("h"):
    print("$20")
else:
    print("$100")