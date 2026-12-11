def calculate_area(length, width, height):
    return length * width * height

def calculate_perimeter(length, width, height):
    return 4 * (length + width + height)

def print_dimensions(length, width, height):
    print(f"Length: {length}, Width: {width}, Height: {height}")

# Using the functions
length = 5
width = 3
height = 2

print(calculate_area(length, width, height))
print(calculate_perimeter(length, width, height))
print_dimensions(length, width, height)







class Box:
    def __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.length * self.width * self.height

    def calculate_perimeter(self):
        return 4 * (self.length + self.width + self.height)

    def print_dimensions(self):
        print(f"Length: {self.length}, Width: {self.width}, Height: {self.height}")

# Using the class
box = Box(5, 3, 2)
print(box.calculate_area())
print(box.calculate_perimeter())
box.print_dimensions()


