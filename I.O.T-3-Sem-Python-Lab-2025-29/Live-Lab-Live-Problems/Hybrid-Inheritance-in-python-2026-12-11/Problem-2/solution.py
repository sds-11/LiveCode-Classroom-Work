# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Shape Area & Color (Combining Independent Features))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 9:39 AM

# Write your Python solution below
class Shape:
    def describe(self,name):
         self.name = name
         return (f"This is a {self.name}.")

class Rectangle(Shape):
    def area(self, width , height):
        self.width = width
        self.height = height
        return (f"The width = {self.width}.")
        return (f"The height = {self.height}.")
        
class Color:
    def get_color(self,color):
        self.color = color
        return (f"The colour is {self.color}.")

class ColoredRectangle(Rectangle , Color):
    pass

r = ColoredRectangle()
s = Shape()
print(s.describe("Rectangle"))
print(r.area(34,56))
print(r.get_color("Blue"))



