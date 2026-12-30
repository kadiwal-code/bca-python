student = ("Asha", 101, 84)
single_score = (84,)

print("Tuple:", student)
print("First item:", student[0])
print("Last two:", student[1:])
print("Single-item tuple:", single_score)

name, roll_no, marks = student
print(f"{name} | Roll {roll_no} | Marks {marks}")
