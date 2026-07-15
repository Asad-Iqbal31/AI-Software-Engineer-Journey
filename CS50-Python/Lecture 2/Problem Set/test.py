s = "AAA22A"

word = ""
idx = -1

for n in s:
    if n.isnumeric():
        idx=s.index(n)
        break

word = s[idx:]

print(word.isnumeric())

print(True and True and False)

