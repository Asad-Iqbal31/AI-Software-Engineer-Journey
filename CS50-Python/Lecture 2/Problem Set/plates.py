import string
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
   return starts_with_two_letters(s) and plate_len(s) and plate_number(s) and has_punctuation(s)


def starts_with_two_letters(s):
    if len(s) >= 2:
        if s[0].isalpha() and s[1].isalpha():
            return True
    return False

def plate_len(s):
    return 2 <= len(s) <= 6

def plate_number(s):
    word = ""
    idx = -1

    if s.isalpha():
        return True
    else:
        for i in range(len(s)):
            if s[i].isnumeric():
                idx = i
                break
        word = s[idx:]
        if word.startswith("0"):
            return False
        else:
            return word.isnumeric()

def has_punctuation(s):
    punctuation_set = set(string.punctuation)
    punctuation_set.add(" ")

    for char in s:
        if char in punctuation_set:
            return False

    return True

main()



 # for n in s:
        #     if n.isnumeric():
        #         idx=s.index(n)
        #         break




        # if len(s) > 1 and len(s) < 7:
    #     return True
    # return False