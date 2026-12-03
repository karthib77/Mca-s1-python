
class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def __lt__(self, other):
        return self.area() < other.area()


l1 = int(input("Enter length of rectangle 1: "))
w1 = int(input("Enter width of rectangle 1: "))
r1 = Rectangle(l1, w1)

l2 = int(input("Enter length of rectangle 2: "))
w2 = int(input("Enter width of rectangle 2: "))
r2 = Rectangle(l2, w2)

print("Area of rectangle 1:", r1.area())
print("Area of rectangle 2:", r2.area())

if r1 < r2:
    print("Rectangle 1 has smaller area")
elif r2 < r1:
    print("Rectangle 2 has smaller area")
else:
    print("Both rectangles have equal area")
