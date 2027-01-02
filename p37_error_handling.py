try:
    number = int(input("Enter an integer: "))
    divisor = int(input("Enter a divisor: "))
    result = number / divisor
    print("Result:", result)
except ValueError:
    print("Please enter whole numbers only.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("Program finished.")
