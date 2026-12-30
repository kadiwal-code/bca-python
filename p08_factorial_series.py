n = int(input("Factorials up to: "))

if n < 0:
    print("Enter a non-negative integer.")
else:
    factorial = 1
    print("0! = 1")
    for number in range(1, n + 1):
        factorial *= number
        print(f"{number}! = {factorial}")
