numbers = [1, 1, 2, 3, 4, 3, 0, 0]
unique = []

for number in numbers:
    if number not in unique:
        unique.append(number)

print("Before:", numbers)
print("After:", unique)
