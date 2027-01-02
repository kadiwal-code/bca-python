a = [1, 2, 3]
b = a
c = [1, 2, 3]
print("id(a):", id(a))
print("id(b):", id(b))
print("id(c):", id(c))
print("a is b:", a is b)
print("a is c:", a is c)
print("a == c:", a == c)
