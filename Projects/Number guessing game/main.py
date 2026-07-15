def main():
    number = 7
    number_guessing_game(number)

def number_guessing_game(number):
    while True:
        guess = int(input("Enter a guess number? "))

        if guess > number:
            print("Too high")
        elif guess < number:
            print("Too low")
        else:
            print("Correct!")
            break

if __name__ == "__main__":
    main()