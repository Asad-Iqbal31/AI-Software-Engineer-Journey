name = input("camelCase: ")
word = ""

for ch in name:
    if ch.islower():
        word += ch
    else:
        word += "_" + ch.lower()


print("snake_case:",word)



















# name = input("camelCase: ")
# word = ""
# words = []

# for ch in name:
#     if ch.islower():
#         word += ch
#     else:
#         words.append(word.lower())
#         word = ch
# words.append(word.lower())

# print("snake_case: ",end="")

# for word in words:
#     if word != words[-1]:
#         print(word,end="_")
#     else:
#         print(word,end="")
