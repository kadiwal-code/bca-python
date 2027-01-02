number = int(input("Enter an integer: "))
if number < 0:
    print("Not an Armstrong number")
else:
    digits = str(number)
    power = len(digits)
    total = 0
    for digit in digits:
        total = total + int(digit) ** power
    if total == number:
        print("Armstrong number")
    else:
        print("Not an Armstrong number")
