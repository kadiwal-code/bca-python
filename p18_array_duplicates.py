from array import array

numbers = array("i", [4, 1, 4, 2, 1, 4, 3])
duplicates = []

for value in numbers:
    if numbers.count(value) > 1 and value not in duplicates:
        duplicates.append(value)

print("Duplicate values:", duplicates)
