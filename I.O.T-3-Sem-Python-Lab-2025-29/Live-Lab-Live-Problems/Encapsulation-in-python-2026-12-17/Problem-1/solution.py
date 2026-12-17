# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Create a Student class with a private variable __marks)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Thursday, December 17, 2026 at 10:09 AM

# Write your Python solution below
class Number:
    def __init__(self,marks):
        self.__marks = marks

    def get_marks(self):
         return self.__marks

    def set_marks(self,marks):
        if (0<marks<100):
            self.__marks = marks

n = Number(96)
print(n.get_marks())
n.set_marks(98)
print(n.get_marks())