count = 0
number = 2
while count < 10:
    prime = True
    for divisor in range(2, number):
        if number % divisor == 0:
            prime = False
    if prime:
        print(number, end=" ")
        count = count + 1
    number = number + 1
print()
