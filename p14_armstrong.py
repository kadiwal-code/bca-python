number = int(input("Enter an integer: "))
digits = str(abs(number))
power = len(digits)
total = sum(int(digit) ** power for digit in digits)

if number >= 0 and total == number:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
