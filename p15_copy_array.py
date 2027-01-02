from array import array
original = array("i", [10, 20, 30])
copied = array("i")
for value in original:
    copied.append(value)
print("Original:", original.tolist())
print("Copied:", copied.tolist())
