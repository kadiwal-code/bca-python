numbers = [10, 20, 30, 40]
target = int(input("Enter the value to search: "))
index = 0
for value in numbers:
    if value == target:
        print("Found at index", index)
        break
    index = index + 1
else:
    print("Not found")
