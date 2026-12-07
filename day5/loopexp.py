# A company wants to display attendance for 5 employees.
#
# Your task:
#
# Write a Python program using a for loop to print:
from multiprocessing.reduction import duplicate

# attendence=6
# for a in range(1,attendence):
#     print(f"{a}-present")

# A company has 5 employees. Their monthly salaries are:
# salaries = [25000, 30000, 45000, 50000, 60000]
#
#
#
# Your task: Use a for loop to print each employee's salary.
#
# Expected output:
# Employee 1 salary: 25000
# Employee 2 salary: 30000
# Employee 3 salary: 45000
# Employee 4 salary: 50000
# Employee 5 salary: 60000
# salaries = [25000, 30000, 45000, 50000, 60000]
# count=0
# for i in salaries:
#     count+=1
#     print(f"employee {count} salary:{i}")

# A company stores employee salaries in a list:



# The company provides a 10% bonus to every employee.
#
# Your task:
# 1. Use a for loop.
# 2. Calculate a 10% bonus for each employee.
# 3. Calculate the final salary (salary + bonus).
# 4. Print the employee number, original salary, bonus, and final salary.
# Expected output:
# Employee 1: Salary=25000, Bonus=2500, Final Salary=27500
# Employee 2: Salary=30000, Bonus=3000, Final Salary=33000
...


# salaries = [25000, 30000, 45000, 50000, 60000]
# for sal in range (len(salaries)):
#     bonus=salaries[sal]*10/100
#     final_salary=bonus+salaries[sal]
#     print(f"employee{sal+1}:salary={salaries[sal]},final_salary={final_salary} ,bonus={bonus}")
#
#
# The company provides a bonus only to employees earning ₹30,000 or more.
#
# Your task:
# 1. Use a for loop.
# 2. Check each employee's salary using if.
# 3. Print the employee number and salary if eligible.
# 4. Count how many employees are eligible.
# Expected output:
# Employee 3 - Salary: 32000
# Employee 4 - Salary: 45000
# Employee 5 - Salary: 60000
#
# Total eligible employees: 3
# salaries = [18000, 25000, 32000, 45000, 60000]
# count=0
# for sal in range(len(salaries)):
#     if salaries[sal]>=30000:
#         count+=1
#         print(f"employee{sal+1}-salary{salaries[sal]}")
# print(count)
# A company stores employee salaries:
# salaries = [18000, 25000, 32000, 45000, 60000]
#
#
#
# Your task:
# 1. Use a for loop.
# 2. Find the highest salary without using max().
# 3. Print the highest salary.
# salaries = [18000, 25000, 32000, 45000, 60000]
# highest=salaries[0]
# for sal in salaries:
#     if sal>highest:
#         highest=sal
# print(highest)
# salaries = [18000, 25000, 32000, 45000, 60000]
# lowest=salaries[0]
# for sal in salaries:
#     if sal<lowest:
#         lowest=sal
# print(lowest)
# Use a for loop to calculate the total salary.
# Calculate
# the
# average
# salary.
#
# Print
# the
# total and average

# salaries = [18000, 25000, 32000, 45000, 60000]
# total=0
# for sal in salaries:
#     total+=sal
# average=total/len(salaries)
# print(total)
# print(average)
# Use a for loop.
# Count how many IDs are even.
# Count how many IDs are odd.
# Print both counts.
# employee_ids = [101, 102, 103, 104, 105, 106, 107, 108]
# odd_count=0
# even_count=0
#
# for i in employee_ids:
#     if i %2==0:
#         even_count+=1
#     else:
#         odd_count+=1
# print(even_count)
# print(odd_count)
# Use a for loop.
#     Find
#     which
#     employee
#     IDs
#     appear
#     more
#     than
#     once.
#
# Print each duplicate ID only once




# employee_ids = [101, 102, 103, 101, 104, 102, 105, 103]
# duplicate=[]
# unique=[]
# for emp in employee_ids:
#     if emp not in unique:
#         unique.append(emp)
#     else:
#         if emp not in duplicate:
#          duplicate.append(emp)
# print(duplicate)
# salaries = [25000, 45000, 30000, 60000, 50000]
# first_highest_salary=salaries[0]
# second_highest_salary=salaries[0]
# for i in salaries:
#     if i >first_highest_salary:
#         second_highest_salary = first_highest_salary
#         first_highest_salary=i
#
#     elif i<first_highest_salary and i>second_highest_salary:
#         second_highest_salary=i
# print(second_highest_salary)

# Given the following salary list:
# salaries = [18000, 25000, 32000, 45000, 60000, 28000, 75000, 35000]
#
#
#
# Your task:
#
# Use a for loop and conditional statements to count:
# 1. Employees earning below ₹30,000.
# 2. Employees earning between ₹30,000 and ₹50,000 (inclusive).
# 3. Employees earning above ₹50,000.
# Expected output:
# Below 30000: 3
# Between 30000 and 50000: 3
# Above 50000: 2
# salaries = [18000, 25000, 32000, 45000, 60000, 28000, 75000, 35000]
# below_count=0
# between_count=0
# above_count=0
# for sal in salaries:
#     if sal<30000 and sal>0:
#         below_count+=1
#     elif sal>=30000 and sal<=50000:
#         between_count+=1
#     else:
#         above_count+=1
# print(f"below_count: {below_count}")
# print(f"between_count: {between_count}")
# print(f"above_count: {above_count}")
# employee_ids = [101, 102, 103, 104, 105]
#
# for emp in  range(len(employee_ids)-1,-1,-1):
#     print(employee_ids[emp])
# employee_id = 101
# while employee_id <106:
#     print(employee_id)
#     employee_id = employee_id + 1
# day = 1
# while day<6:
#     print(f'day {day}-present')
#     day += 1
# daily_sales = [1000, 2000, 1500, 3000, 2500]
# i=0
# total_sales=0
# while i<len(daily_sales):
#     total_sales+=daily_sales[i]
#     i += 1
# print(total_sales)
# salaries = [18000, 25000, 32000, 45000, 60000, 28000]
# i=0
# count=0
# while i<len(salaries):
#     if salaries[i]>=30000:
#         count+=1
#     i+=1
# print(f"count of employees: {count}")
# salaries = [25000, 45000, 30000, 60000, 50000]
# i=0
# highest=salaries[0]
# while i < len(salaries):
#     if salaries[i]>highest:
#         highest=salaries[i]
#     i+=1
# print(highest)
# salaries = [25000, 45000, 30000, 60000, 50000]
# i=0
# lowest=salaries[0]
# while i<len(salaries):
#     if lowest>salaries[i]:
#         lowest=salaries[i]
#     i+=1
# print(lowest)
# salaries = [18000, 25000, 32000, 45000, 60000]
# total=0
# average=0
# i=0
# while i<len(salaries):
#     total+=salaries[i]
#     i+=1
# average=total/len(salaries)
# print(f"toatal salary: {total}")
# print(f"average salary: {average}")
salaries = [60000, 60000, 55000, 45000, 30000]

highest = salaries[0]
second_highest = None

for num in salaries:
    if num > highest:
        second_highest = highest
        highest = num

    elif num < highest:
        if second_highest is None or num > second_highest:
            second_highest = num

if second_highest is None:
    print("Second highest salary not available")
else:
    print(f"Second highest salary: {second_highest}")











