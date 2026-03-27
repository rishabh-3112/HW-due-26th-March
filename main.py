import math

def calculate_circumference(radius):
    """
    Calculates the circumference of a circle given its radius.
    Formula: 2 * pi * radius
    """
    circumference = 2 * math.pi * radius
    return circumference

r = float(input("Enter the radius of the circle: "))
result = calculate_circumference(r)

print(f"The circumference of a circle with radius {r} is: {result:.2f}")
