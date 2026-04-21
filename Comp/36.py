import math

# Class for Cube
class Cube:
    def __init__(self, side):
        self.side = side

    def surface_area(self):
        return 6 * (self.side ** 2)

    def volume(self):
        return self.side ** 3


# Class for Sphere
class Sphere:
    def __init__(self, radius):
        self.radius = radius

    def surface_area(self):
        return 4 * math.pi * (self.radius ** 2)

    def volume(self):
        return (4/3) * math.pi * (self.radius ** 3)


# Example usage
side = float(input("Enter side of cube: "))
cube = Cube(side)
print("Cube Surface Area:", cube.surface_area())
print("Cube Volume:", cube.volume())

radius = float(input("\nEnter radius of sphere: "))
sphere = Sphere(radius)
print("Sphere Surface Area:", sphere.surface_area())
print("Sphere Volume:", sphere.volume())