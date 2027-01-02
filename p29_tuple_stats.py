numbers = (10, 20, 30, 40)
total = 0
for number in numbers:
    total = total + number
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", total)
print("Average:", total / len(numbers))
