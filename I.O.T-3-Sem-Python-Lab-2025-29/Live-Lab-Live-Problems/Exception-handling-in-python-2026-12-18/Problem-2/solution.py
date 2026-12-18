# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Valid Integer Input (ValueError))
# Score: 1/1 (3/3 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 7:28 AM

# Write your Python solution below

try:
    age = int(input("Enter the age: "))
    if (age>=0):
        print("Your age is ",age)
    else:
        raise ValueError
except ValueError:
    print("Invalid Input! Please enter a valid number.")

finally:
    print("Try and Except executed successfully!")