from array import array

values = array("i", [10, 20, 30, 20])
print("Start:", values.tolist())

values.append(40)
print("append(40):", values.tolist())

values.insert(1, 15)
print("insert(1, 15):", values.tolist())

values.remove(20)
print("remove(20):", values.tolist())

removed = values.pop()
print("pop():", removed)
print("index(30):", values.index(30))
print("tolist():", values.tolist())
print("count(20):", values.count(20))
