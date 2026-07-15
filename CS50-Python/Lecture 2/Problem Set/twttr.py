VOWELS = {"a","e","i","o","u"}
text = input("Input: ")
result=""
# checking every character 
for ch in text:
    if ch.lower() not in VOWELS:
        result += ch

print("Output:", result)
