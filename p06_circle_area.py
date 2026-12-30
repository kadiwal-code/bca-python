from math import isfinite, pi

try:
    radius = float(input("Enter radius: "))
except ValueError:
    print("Enter a numeric radius.")
else:
    if not isfinite(radius) or radius < 0:
        print("Radius must be finite and non-negative.")
    else:
        area = pi * radius * radius
        if isfinite(area):
            print(f"Area = {area:.2f} square units")
        else:
            print("Area exceeds the float range.")
