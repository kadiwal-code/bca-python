count = int(input("How many terms? "))

if count < 1:
    print("Enter a positive number of terms.")
else:
    a, b = 0, 1
    series = []
    for _ in range(count):
        series.append(a)
        a, b = b, a + b
    print(*series)
