# employee_name = "Nithish Kumar"
# for index,char in  enumerate(employee_name):
#     if index==0:
#         print(char,index)
#     elif index==4:
#         print(char,index)
#     elif index==12:
#         print(char,index)
# print(employee_name[-3])
# email = "nithish@gmail.com"
# print(email[0:7])
# print(email[8:13])
# print(email[-3:])
# employee_name = "  nithish kumar  "
# print(employee_name.upper())
# print(employee_name.lower())
# print(employee_name.strip())
# email = "nithish@gmail.com"
# # print(email.replace("gmail.com","outlook"))
# email="nithis@gmail.com"
# print(email.find("gmail"))
# print(email.count("i"))
# phone = "9876543210"
# print(phone.isdigit())
# employee_name = "Nithish"
# print(employee_name.isalpha())
# employee_id = "Nithish123"
# print(employee_id.isalnum())
# employee_details = "Nithish,23,Python Developer"
# print(employee_details.split(","))
# employee_details = ["Nithish", "23", "Python Developer"]
# print(",".join(employee_details))
# employee_name = "Nithish"
# age = 23
# salary = 30000
# # Employee Nithish is 23 years old and earns ₹30000.
# print(f"employee {employee_name} is {age} years old and earns {salary} dollars")
# employee_name = "Nithish Kumar"
# count=0
# vowles="aeiouAEIOU"
# for emp in employee_name:
#     if emp.isalpha() and emp not in vowles:
#        count+=1
# print(count)
# employee_name = "Nithish Kumar PYTHON"
# countup=0
# countlo=0
# for emp in employee_name:
#     if emp.isupper():
#         countup+=1
#     elif emp.islower():
#         countlo+=1
# print(countup)
# print(countlo)
# employee_name = "Nithish"
# rev=""
# for emp in employee_name:
#     rev=emp+rev
#
# print(rev)
# word = "madam"
# rev=""
# for letter in word:
#     rev=letter+rev
# if rev==word:
#     print("palindrome")
# else:
#     print("not palindrome")
# print(rev)
# sentence = "Python is easy to learn".split()
# count=0
# for word in sentence:
#     count+=1
# print(count)
# sentence = "Python is easy to learn programming".split()
# count=0
# for word in sentence:
#     if len(word)>4:
#         count+=1
# print(count)
# sentence = "Python Django React SQL".split()
# for word in sentence:
#     output=len(word)
#     print(f"{word} count {output}")
# word = "programming"
# count=0
# for letter in word:
#     if letter=="g":
#         count+=1
# print(count)

# word = "programming"
# uni=""
# dup=""
# for i in word:
#     if i not in uni:
#         uni+=i
#     elif i  in uni and i not in dup:
#         dup+=i
#         print(i)

# sentence = "Python is easy".split()
# result=""
#
# for word in sentence:
#     rev=""
#     for letter in word:
#         rev=letter+rev
#     result=result+rev+" "
#
# print(result)

# sentence = "Python is easy to learn".split()
# rev=""
# for word in sentence:
#     rev=word+" "+rev
# print(rev)
# word = "programming"
# dup=[]
# max_count=0
# max_letter=""
# for letter in word:
#     if letter not in dup:
#         dup.append(letter)
#         count=0
#         for char in word:
#             if char==letter:
#                 count+=1
#         if count>max_count:
#             max_count=count
#             max_letter=letter
# print(max_letter)
# print(max_count)
# word = "programming"
# dup=[]
# for w  in word:
#     if w not in dup:
#         dup.append(w)
#         count=0
#         for c in word:
#             if c==w:
#                 count+=1
#         if count==1:
#             print(w)
#             break
word = "programming"
dup=[]
for w in word:
    if w not in dup:
        dup.append(w)
        count=0
        for c in word:
            if c==w:
                count+=1
        if count==2:
            print(w,count)










