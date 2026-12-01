# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "role": "Developer",
#     "salary": 35000
# }
# print(employee['name'])
# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "role": "Developer",
#     "salary": 35000
# }
# result=employee['salary']=45000
# print(employee)

# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "role": "Developer",
#     "salary": 45000
# }
# result=employee['department']='IT'
# print(employee)

# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "role": "Developer",
#     "salary": 45000,
#     "department": "IT"
# }
# del employee['role']
# print(employee)

# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "salary": 45000,
#     "department": "IT"
# }
# if 'salary' in employee:
#     print(f'{employee["salary"]} exit')
# else:
#     print(f'{employee["salary"]} not exit')

# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "salary": 45000,
#     "department": "IT"
# }
#
# result=employee.keys()
# print(result)

# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "salary": 45000,
#     "department": "IT"
# }
#
# result=employee.values()
# print(result)
# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "salary": 45000,
#     "department": "IT"
# }
# result=employee.items()
# print(result)
# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "salary": 45000,
#     "department": "IT"
# }
# for key,value in employee.items():
#     print(f'{key}:{value}')

# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "salary": 45000,
#     "department": "IT"
# }
# count=0
# for key,value in employee.items():
#     print(f'{key}: {value}')
#     count+=1
# print(count)
# employee = {
#     "id": 101,
#     "name": "Nithish",
#     "salary": 45000,
#     "department": "IT"
# }
# result=len(employee)
# print(result)
# employees = [
#     {
#         "id": 101,
#         "name": "Arun",
#         "skills": ("Python", "Django", "SQL")
#     },
#     {
#         "id": 102,
#         "name": "Kumar",
#         "skills": ("Python", "React", "JavaScript")
#     },
#     {
#         "id": 103,
#         "name": "Priya",
#         "skills": ("Django", "SQL", "React")
#     }
# ]
# for e in employees:
#     if e['id']==102:
#         print(e['name'])
#         break
#
# employees = [
#     {
#         "id": 101,
#         "name": "Arun",
#         "skills": ("Python", "Django", "SQL")
#     },
#     {
#         "id": 102,
#         "name": "Kumar",
#         "skills": ("Python", "React", "JavaScript")
#     },
#     {
#         "id": 103,
#         "name": "Priya",
#         "skills": ("Django", "SQL", "React")
#     }
#     ]
# list1=[]
# for emp in employees:
#     list1.append(emp["name"])
# print(list1)
# employees = [
#     {
#         "id": 101,
#         "name": "Arun",
#         "skills": ("Python", "Django", "SQL")
#     },
#     {
#         "id": 102,
#         "name": "Kumar",
#         "skills": ("Python", "React", "JavaScript")
#     },
#     {
#         "id": 103,
#         "name": "Priya",
#         "skills": ("Django", "SQL", "React")
#     }
#     ]
# for emp in employees:
#     if "Python" in emp["skills"]:
#         print(emp["name"])
employees = [
    {
        "id": 101,
        "name": "Arun",
        "skills": ("Python", "Django", "SQL")
    },
    {
        "id": 102,
        "name": "Kumar",
        "skills": ("Python", "React", "JavaScript")
    },
    {
        "id": 103,
        "name": "Priya",
        "skills": ("Django", "SQL", "React")
    }
    ]
# count=0
# for emp in employees:
#     if "Django" in emp["skills"]:
#         count+=1
# print(count)
# new=dict()
# for emp in employees:
#     name=emp["name"]
#     skill_count=len(emp["skills"])
#     new[name]=skill_count
# print(new)
new=set()
for emp in employees:
    if len(emp["skills"])>2:
        new.add(emp["name"])
print(new)
