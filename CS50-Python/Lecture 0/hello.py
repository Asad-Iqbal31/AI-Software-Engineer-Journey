import pyjokes
def main():
    name = input("Whats your name? ")
    hello(name)
    joke =pyjokes.get_joke()
    print(joke)

def hello(to = "World"):
    print("Hello,",to)


main()

