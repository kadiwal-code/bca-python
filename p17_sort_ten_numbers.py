text = input("Enter 10 integers: ")
numbers = []
for part in text.split():
    numbers.append(int(part))
numbers.sort()
print("Ascending:", end=" ")
for number in numbers:
    print(number, end=" ")
print()
numbers.reverse()
print("Descending:", end=" ")
for number in numbers:
    print(number, end=" ")
print()
