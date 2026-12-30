try:
    numbers = list(map(int, input("Enter 10 integers: ").split()))
except ValueError:
    print("Use whole numbers separated by spaces.")
else:
    if len(numbers) != 10:
        print("Enter exactly 10 integers.")
    else:
        print("Ascending:", *sorted(numbers))
        print("Descending:", *sorted(numbers, reverse=True))
