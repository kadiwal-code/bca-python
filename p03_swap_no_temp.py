a = int(input("First integer: "))
b = int(input("Second integer: "))
print("Before:", a, b)

a, b = b, a

print("After:", a, b)
