class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        area = self.length * self.breadth
        print(f"-> The Area is: {area} square units.")
        return area

    def update_dimensions(self, new_length, new_breadth):
        if new_length > 0 and new_breadth > 0:
            self.length = new_length
            self.breadth = new_breadth
            print(f"-> Success! Dimensions updated to {self.length} x {self.breadth}")
        else:
            print("-> Error: Dimensions must be positive numbers.")

my_rect = Rectangle(1, 1)

print("--- Welcome to the Rectangle Area Calculator ---")

try:
    u_length = float(input("Enter the new length: "))
    u_breadth = float(input("Enter the new breadth: "))

    my_rect.update_dimensions(u_length, u_breadth)

    my_rect.calculate_area()

except ValueError:
    print("Invalid input! Please enter numeric values only.")

print("------------------------------------------------")