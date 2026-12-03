# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Basic Inheritance)
# Score: 0.83/1 (5/6 Test Cases Passed)
# Synced: Thursday, December 3, 2026 at 9:42 AM

# Write your Python solution below
class Animal:
    # def __init__(self,name):
    #     pass
    def eat(self):
        print("Animal is eating.")
class Child (Animal):
    pass
obj = Child()
obj.eat()
