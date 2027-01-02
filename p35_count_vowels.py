file = open("bca.txt")
text = file.read()
file.close()
count = 0
for letter in text:
    if letter.lower() in "aeiou":
        count = count + 1
print("Text:", text)
print("Vowels:", count)
