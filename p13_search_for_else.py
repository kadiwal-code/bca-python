numbers = [12, 7, 19, 5, 19]
target = int(input("Search for: "))

for index, value in enumerate(numbers):
    if value == target:
        print(f"Found at index {index}")
        break
else:
    print("Value not found.")
