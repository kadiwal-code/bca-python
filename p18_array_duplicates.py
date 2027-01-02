from array import array
numbers = array("i", [10, 20, 10, 30, 20, 40])
duplicates = []
for value in numbers:
    count = numbers.count(value)
    if count > 1 and value not in duplicates:
        duplicates.append(value)
print("Duplicates:", duplicates)
