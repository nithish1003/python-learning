# A bank wants to calculate the remaining account balance after a withdrawal.
#
# Write a Python program that:
# 1. Gets the customer's account balance.
# 2. Gets the withdrawal amount.
# 3. Calculates the remaining balance.
# 4. Displays the remaining balance.
# 5. Displays the remainder when the withdrawal amount is divided by 100.
# from day2.conditonal_staement import experience
from day1.problem_five import final_balance
from day1.problem_one import discount

# balance=int(input("enter balance"))
# withdrawal=int(input("enter withdrawal"))
# remaining_balance=balance-withdrawal
# print(remaining_balance)
# print(withdrawal%100)

# Question 2 – Employee Bonus Calculation
# A company gives employees a bonus of 10% of their monthly salary.
#
# Write a Python program that:
# 1. Gets the employee's monthly salary.
# 2. Calculates 10% bonus.
# 3. Calculates the final salary (monthly salary + bonus).
# 4. Displays the bonus and final salary

# monthly_salary=int(input("enter monthy salary: "))
# bonus=monthly_salary*10/100
# final_salary=monthly_salary+bonus
# print(final_salary)
# print(bonus)

# Question 3 – E-commerce Discount
# An online shopping company provides a discount based on the product price.
#
# Write a Python program that:
# 1. Gets the product price.
# 2. Calculates a 15% discount.
# 3. Calculates the final price after discount.
# 4. Displays the discount amount and final price.

# product_price=int(input("enter product price:"))
# discount=product_price*15/100
# final_price=product_price-discount
# print(final_price)
# print(discount)

# Question 4 – Comparison Operators
# A company wants to check employee eligibility for a salary bonus.
#
# Write a Python program that:
# 1. Gets the employee's salary.
# 2. Checks whether the salary is greater than or equal to ₹30,000.
# 3. Displays the comparison result (True or False).

# salary=int(input("enter your salary"))
# if salary>=30000:
#    print("true")
# else:
#    print("false")

# Question 5 – Logical Operators
# A company gives employees a bonus only when:
# - Salary is greater than or equal to ₹30,000.
# - Experience is greater than or equal to 2 years.

# salary=int(input("enter salary"))
# experience=int(input("enter experience"))
# if salary>=30000 and experience>=2:
#     print("true")
# else:
#     print("false")

# A company offers free delivery when:
# - Order amount is greater than or equal to ₹1,000, OR
# - Customer is a premium member.
# Write a Python program that:
# 1. Gets the order amount.
# 2. Gets premium membership status (true or false).
# 3. Checks both conditions using or.
# 4. Displays the Boolean result.

# amount=int(input("enter amount:"))
# membership_status=input("enter status:").lower()=="true"
# print(amount>=1000 or membership_status)

# A banking application stores a customer's balance.
#
# Write a Python program that:
# 1. Gets the initial account balance.
# 2. Adds ₹2,000 using the += operator.
# 3. Deducts ₹500 using the -= operator.
# 4. Displays the final balance

# balance=int(input("enter balance"))
# balance+=2000
# balance-=500
# print(balance)
# employees = ["Arun", "Kumar", "Priya", "Nithish"]
# name=input("enter name")
# print(name in employees)
# a = [10, 20, 30]
# b = a
# c = [10, 20, 30]
# print(a is b)
# print(a is c)
# print(a == c)
# An online shopping company wants to validate a customer's
#
# An order is accepted when:
# - Order amount is at least ₹500.
# - Quantity is greater than 0.
# - Customer is either a premium member OR the order amount is at least ₹2,000.
# Write a Python program that:
# 1. Gets order amount.
# 2. Gets quantity.
# 3. Gets premium membership status (true or false).
# 4. Checks all three rules using comparison and logical operators.
# 5. Prints True or False
# amount=int(input("enter amount"))
# quantity=int(input("enter quantity"))
# premium_stauts=input("enter status true or false").lower()=="true"
# print(amount>=500)
# print(quantity>0)
# print(premium_stauts or amount>=2000)
# A company checks an employee's salary and displays the category:
# Monthly salary	Category
# ₹50,000 or above	High Salary
# ₹30,000–₹49,999	Medium Salary
# Below ₹30,000	Low Salary
#
# Your task:
# 1. Get the monthly salary using input().
# 2. Convert it into an integer.
# 3. Use if, elif, and else.
# 4. Print the correct salary category.
# month_salary=float(input("enter salary"))
# if month_salary>=50000:
#     print("high_salary")
# elif month_salary>=30000:
#     print("medium salary")
# else:
#     print("low salary")
# An online shopping company provides discounts based on the order amount:
# Order amount	Discount
# ₹5,000 or above	20%
# ₹2,000–₹4,999	10%
# Below ₹2,000	No discount
#
# Your task:
# 1. Get the order amount from the user.
# 2. Use if, elif, and else.
# 3. Calculate the discount amount.
# 4. Print the final amount after discount.
# amount=int(input("enter amount"))
# if amount>=5000:
#     discount=amount*20/100
#     final_amount=amount-discount
#     print("discount",discount)
#     print(final_amount)
# elif amount>=2000:
#     discount=amount*10/100
#     final_amount=amount-discount
#     print("discount",discount)
#     print(final_amount)
# else:
#     print(amount)
#     print("no discount")

# Problem 3 – Employee Bonus Eligibility
# A company calculates employee bonuses based on experience:
# Experience	Bonus
# 5 years or more	15% of salary
# 2–4 years	10% of salary
# Below 2 years	No bonus
#
# Your task:
# 1. Get monthly salary.
# 2. Get years of experience.
# 3. Use if, elif, and else.
# 4. Calculate and print the bonus amount.
# 5. Print the final salary after bonus.

# salary=int(input("enter your salary"))
# experience=int(input("enter your experience"))
# if experience>=5:
#     bonus=salary*15/100
#     print(bonus)
#     final_salary=salary+bonus
#     print(final_salary)
# elif experience>=2:
#     bonus=salary*10/100
#     print(bonus)
#     final_salary=salary+bonus
#     print(final_salary)
# else:
#     print(salary)
#     print("no bonus")

# A college calculates grades based on marks:
# Marks	Grade
# 90–100	A
# 75–89	B
# 60–74	C
# 40–59	D
# Below 40	Fail
#
# Your task:
# 1. Get marks from the user.
# 2. Use if, elif, and else.
# 3. Print the appropriate grade.
# 4. Also handle invalid marks (less than 0 or greater than 100).
# mark=int(input("enter mark"))
# if mark<0 or mark >100:
#     print("Invalid mark")
# elif (mark>=90) and (mark<=100):
#     print("A")
# elif mark>=75 and mark<=89:
#     print("B")
# elif mark>=60 and mark<=74:
#     print("C")
# elif mark>=40 and mark<=59:
#     print("D")
# else:
#     print("F")
# Problem 5 – ATM Withdrawal System
# An ATM follows these rules:
# - If withdrawal amount is less than or equal to zero → Invalid amount.
# - If withdrawal amount is greater than account balance → Insufficient balance.
# - Otherwise → Successful withdrawal and display the remaining balance.
# Your task: Write a Python program using if, elif, and else

# amount=int(input("enter amount"))
# balance=int(input("enter balance"))
# if amount<=0:
#     print("invalid amount")
# elif amount>balance:
#     print("insufficient balance")
# else:
#     final_balance=balance-amount
#     print(f"sucessfully withdrwal amount{amount} -balance={final_balance}")
# A company login system has these rules:
# 1. Check whether the username is correct.
# 2. If the username is correct, check the password.
# 3. If both are correct, print "Login successful".
# 4. If the username is correct but password is wrong, print "Incorrect password".
# 5. If the username is wrong, print "Invalid username
# username=input("enter your username")
# password=int(input("enter your password"))
# if username == "admin":
#     if password == 123:
#         print("login successful")
#     else:
#         print("invlaid password")
# else:
#     print("invalid username")

# A bank allows money transfers only when:
# 1. Account is active.
# 2. If active, check whether the account balance is at least ₹1,000.
# 3. If both conditions are satisfied, print "Transfer allowed".
# 4. If account is active but balance is below ₹1,000, print "Insufficient balance".
# 5. If account is inactive, print "Account inactive".
# Your task: Write this using nested if statement
# account_status=input("enter active or not active")
# balance=int(input("enter balance"))
# if account_status=="active":
#     if balance>=1000:
#         print("transfered allowed")
#     else:
#         print("insufficient_balance")
# else:
#     print("account is inactive")

# A company has three employee roles: admin, manager, and employee.
#
# Rules:
# 1. If role is admin, print "Full access".
# 2. If role is manager, check experience:
#    - 3 years or more → "Manager access granted"
#    - Below 3 years → "Access denied"
# 3. If role is employee, print "Limited access".
# 4. Any other role → "Invalid role"

# role=input("enter role admin or manager or employee").lower()
# experience=int(input("enter experience"))
# if role=="admin":
#     print("full access")
# elif role=="manager":
#     if experience>=3:
#         print("manager access granted")
#     else:
#         print("access denied")
# elif role=="employee":
#     print("limited access")
# else:
#     print("wrong role")


# An e-commerce company processes orders using these rules:
# 1. Ask for the order amount.
# 2. Ask whether the customer is a premium member (yes or no).
# 3. If the amount is at least ₹1,000:
#    - If the customer is premium → Print "20% discount"
#    - Otherwise → Print "10% discount"
# 4. If the amount is below ₹1,000 → Print "No discount"

# order_amount=int(input("enter amount"))
# premium_member=input("enter yes or no").lower()
# if order_amount>=1000:
#     if premium_member=="yes":
#         discount=order_amount*20/100
#         final_amount=order_amount-discount
#         print(discount)
#         print(final_amount)
#     else:
#         discount=order_amount*10/100
#         final_amount=order_amount-discount
#         print(discount)
#         print(final_amount)
# else:
#     print("no discount")

