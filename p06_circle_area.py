radius = float(input("Enter the radius: "))
if radius < 0:
    print("Radius cannot be negative.")
else:
    area = 3.1416 * radius * radius
    print("Area =", round(area, 2), "square units")
