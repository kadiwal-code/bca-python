numbers = [2, 3, 4, 5]
squares = list(map(lambda number: number ** 2, numbers))
print("Squares:", squares)

students = [("Asha", 84), ("Dev", 76), ("Mira", 91)]
ranked = sorted(students, key=lambda row: row[1], reverse=True)
print("By marks:", ranked)
