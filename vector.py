from math import sqrt

class Vector:
    def __init__(self, x, y, name=""):
        self.x = x
        self.y = y
        self.name = name

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        return Vector(self.x * k, self.y * k)

    def __truediv__(self, k):
        return Vector(self.x / k, self.y / k)

    def __str__(self):
        return f"{self.x}, {self.y}"

    def normalize(self):
        length = self.getLength()
        if length == 0:
            return Vector(0, 0)
        return Vector(self.x / length, self.y / length)

    def dotProduct(self, other):
        return self.x * other.x + self.y * other.y

    def limit(self, maxLength):
        length = self.getLength()
        if length <= maxLength:
            return Vector(self.x, self.y)
        scale = maxLength / length
        return Vector(self.x * scale, self.y * scale)

    def getLength(self):
        return sqrt(self.x**2 + self.y**2)

    def distance(self, other):
        return (self - other).getLength()
