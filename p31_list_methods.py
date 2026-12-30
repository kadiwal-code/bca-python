items = [7, 2, 5, 2, 9, 1, 4]
print("Start:", items)

items.append(8)
print("append(8):", items)

items.insert(1, 6)
print("insert(1, 6):", items)

saved = items.copy()
print("copy():", saved)

items.extend([10, 11])
print("extend([10, 11]):", items)
print("count(2):", items.count(2))

items.remove(2)
print("remove(2):", items)

removed = items.pop()
print("pop():", removed)

items.sort()
print("sort():", items)

items.reverse()
print("reverse():", items)

items.clear()
print("clear():", items)
