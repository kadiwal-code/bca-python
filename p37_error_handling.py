try:
    numerator = int(input("Numerator: "))
    denominator = int(input("Denominator: "))
    result = numerator / denominator
except ValueError:
    print("Enter valid integers.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print(f"Result: {result:.2f}")
finally:
    print("Program finished.")
