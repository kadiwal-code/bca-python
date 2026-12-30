number = int(input("Enter an integer: "))
remaining = abs(number)
total = 0

while remaining > 0:
    total += remaining % 10
    remaining //= 10

print("Sum of digits:", total)
