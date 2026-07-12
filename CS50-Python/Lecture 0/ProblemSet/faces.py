def main():
    message =input("Enter your message: ")
    text = convert(message)

    print(text)

def convert(message):
    return message.replace(":)","🙂").replace(":(","🙁")

main()