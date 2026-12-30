number = int(input("Enter an integer: "))
remaining = number
reverse = 0

while remaining > 0:
    reverse = reverse * 10 + remaining % 10
    remaining //= 10

if number >= 0 and number == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")
