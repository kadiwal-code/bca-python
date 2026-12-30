from array import array

original = array("i", [10, 20, 30])
copied = array(original.typecode, original)
copied.append(40)

print("Original:", original.tolist())
print("Copy:", copied.tolist())
