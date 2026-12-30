try:
    numbers = tuple(map(int, input("Enter integers: ").split()))
except ValueError:
    print("Use whole numbers separated by spaces.")
else:
    if numbers:
        total = sum(numbers)
        print("Tuple:", numbers)
        print("Minimum:", min(numbers))
        print("Maximum:", max(numbers))
        print("Sum:", total)
        print(f"Average: {total / len(numbers):.2f}")
    else:
        print("Enter at least one integer.")
