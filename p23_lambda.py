square = lambda number: number * number
print("Square of 5:", square(5))
numbers = [1, 2, 3, 4, 5]
squares = []
for number in numbers:
    squares.append(square(number))
print("Squares:", squares)
students = [("Asha", 88), ("Rahul", 92), ("Meera", 85)]
students.sort(key=lambda student: student[1])
print("By marks:", students)
