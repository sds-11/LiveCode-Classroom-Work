# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 4 (Q.4 Constructor Overriding)
# Score: 1/1 (2/2 Test Cases Passed)
# Synced: Thursday, December 3, 2026 at 10:11 AM

# Write your Python solution below
class Parent:
    num = 1
    def __init__(self,name,age):
        self.name = name
        self.age = age
class Student(Parent):
    pass
obj = Student("abc","xyz")
print(obj.name)
print(obj.age)

    
