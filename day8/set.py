# departments = {"IT", "HR", "Finance", "IT", "HR"}
#
#
# len=0
# for department in departments:
#     len+=1
# print(len)
# employees = {"Arun", "Bala", "Kumar", "Ravi"}
# employees.remove("Bala")
# print(employees)
# employees = {"Arun", "Bala", "Kumar", "Ravi"}
# employees.discard("Bala")
# print(employees)
# employees = {"Arun", "Bala", "Kumar", "Ravi"}
# employees.clear()
# print(employees)
# employees = {"Arun", "Bala", "Kumar", "Ravi"}
# employees.update(["priya","divya"])
# print(employees)
# employees = {"Arun", "Bala", "Kumar", "Ravi"}
# emp=employees.copy()
# print(emp)

# employees = {"Arun", "Bala", "Kumar", "Ravi"}
# print("Bala" in employees)

# employees = {"Arun", "Bala", "Kumar", "Ravi"}
# print("Priya" not in employees)

# employees = {"Arun", "Bala", "Kumar", "Ravi", "Arun"}
# print(len(employees))

# employees = {"Arun", "Bala", "Kumar", "Ravi"}
# print(employees.pop())
# result=len(employees)
# print(result)

# required_skills = {"Python", "SQL"}
# employee_skills = {"Python", "SQL", "Django", "React"}
# print(required_skills.issubset(employee_skills))

# required_skills = {"Python", "SQL"}
# employee_skills = {"Python", "SQL", "Django", "React"}
# # print(employee_skills.issuperset(required_skills))
# team_a = {"Python", "SQL"}
# team_b = {"Java", "C++", "React"}
# print(team_a.isdisjoint(team_b))
# team_a = {"Python", "SQL", "Django"}
# team_b = {"Java", "SQL", "React"}
# print(team_a.isdisjoint(team_b))

# Create a set containing the squares of numbers from 1 to 5 using set comprehension.
#
# Expected elements: {1, 4, 9, 16, 25}
# print({i**2  for i in range(1,6) })
# numbers = [10, 20, 10, 30, 20, 40, 50, 30]
# num=set(numbers)
# print(num)
# registered_users = ["Arun", "Bala", "Arun", "Kumar", "Bala", "Ravi"]
# reg=set(registered_users)
# print(len(reg))
#
# registered_users = ["Arun", "Bala", "Arun", "Kumar", "Bala", "Ravi"]
# uni=[]
# count=0
# for user in registered_users:
#     if user not in uni:
#         uni.append(user)
#         count += 1
# print(count)

