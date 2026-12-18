# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Safe Division (ZeroDivisionError))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 7:08 AM

# Write your Python solution below
x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))

try:
    if (x!=0):
        print(x/y)

except:
    print("ZeroDivisionError: Cannot divide by zero!")


