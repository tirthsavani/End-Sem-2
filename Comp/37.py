import math

# Class for Circle
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def perimeter(self):  # circumference
        return 2 * math.pi * self.radius

    def area(self):
        return math.pi * (self.radius ** 2)

# Accept input from user
r = float(input("Enter radius of the circle: "))

# Create object
c = Circle(r)

# Display results
print("Circumference:", c.perimeter())
print("Area:", c.area())