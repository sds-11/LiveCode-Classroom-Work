# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Q2. Employee Skills)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 9:23 AM

# Write your Python solution below
class Programming:
    def python_skill(self,skill):
        print("The Python skills are important.")
class Communication:
    def communication_skill(self,skills):
        print("The Communication skills are important")
class Developer(Programming,Communication):
    pass
obj = Developer()
obj.python_skill("dfs")
obj.communication_skill("dsf")
    
        