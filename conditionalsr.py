''' flow control statements
            definition: flow control statements are used to control the flow of execution of the program based on certain conditions.
      1.conditional statements
            definition: conditional statements are used to execute a block of code based on certain conditions.
         i] if statement
         ii] if else statement
         iii] if elif else statement
      2.looping statements
         i] for loop
            ii] while loop
      3.transfer statements
         i] break statement
      
      
'''

#i] if statement
#  definition: if statement is used to execute a block of code if the condition is true.

# print(start..)
# num=int(input("Enter a number: ")  )
# if num>0:
#     print("Positive number")
# print(stop..)


# print("start..")
# num=int(input("Enter a number: ")  )
# if num%5 == 0:
#     print(num,"is divisible by 5")
# print("stop..")


# age=int(input("Enter your age: "))
# if age>=18:
#     print("You are eligible to vote")


# numbers=[10,-20,30,40,-50,60,70,-80,90,100]
# #wap to all negative numbers from the list
# for num in numbers:
#     if num<0:
#         print(num)


# numbers=[10,-20,30,40,-50,60,70,-80,90,100]
# #write program to print all positive numbers from the list
# for num in numbers:
#     if num>0:
#         print(num)


# numbers=[1,2,3,4,5,6,7,8,9,10]
# #wap to print all even[divide by 2] numbers from the list 
# for num in numbers:
#     if num%2==0:
#         print(num)


# numbers=[1,2,3,4,5,6,7,8,9,10]
# #wap to print all odd[not divide by 2] numbers from the list
# for num in numbers :
#     if num %2!=0:
#         print(num)


# numbers=[10,-20,30,40,-50,60,70,-80,90,100]
# #wap to print all positive numbers from the list
# for num in numbers:
#     positive=[]
#     if num>0:
#         positive.append(num)
# print(positive)


# students = ["Pranav","varun","arun","vijay","sumit","vaishali","vaibhav","ajay"]
# for student in students:
#     if  student. startswith("v"):
#         print(student)


# students = ["Pranav","varun","arun","vijay","sumit","vaishali","vaibhav","ajay"]
# #print list reverse name 
# for student in students:
#     if student.reverse():
#         print(student)
        

'''ii] if else statement
   
   syntax:
        if condition:
            block of code
        else:
            block of code
'''


# print("start..")
# num=int(input("Enter Number:"))
# if num>50:
#       print(f"{num} is greater than equal 50")
# else:
#       print(f"{num} is less than 50")
# print("stop..")

# print("start..")
# num=int(input("Enter Number:"))
# if num%10==0:
#       print(f"{num} is divisible by 10")
# else:
#       print(f"{num} is not divisible by 10")
# print("stop..")

#write a program to check no is positive or nigative

# print("start..")
# num= int(input("Enter a number:"))

# if num>=0:
#     print(f"{num} is a positive number")
# else:
#     print(f"{num} is a negative number")
# print("stop..")

#Wap to check whether the given number is even or odd
# print("start")
# num =int(input("Enter the Number:"))
# if num==2:
#     print(f"{num} is an even number")
# else:
#     print(f"{num} is an odd number")
# print("stop..")

#user---> username and password ---->T:login ------->F: invalid username and password
# print("start")
# username="admin"
# password="123"
# user=input(" username:")
# pass=input(" password:")
# if user==username and pass==password:
#     print("Login successful")
# else:
#     print("Invalid username and password")
# print("stop..")

#ATM Pin Varification

# PIN=123
# user=input("inter thir PIN:" )
# if user==PIN:
#     print("access Granted")
# else:
#     print("Invalid Pass ") 

#OnlineShopping Discount Eligiblity

# amount=eval(input("Total Purchase amount"))
# if amount>=5000:
#       print("you are eligible 20% Discount")   
# else:
#       print("Not Eligible")

#Wrp to print low salary list and high salary list

# emp_sal=[10000,20000,30000,40000,50000,60000,70000,80000]
# high_salary=[]
# low_salary=[]
# for salary in emp_sal: 
#       if salary>=50000:
#         high_salary.append(salary)    
#       else:
#         low_salary.append(salary)
    
# print("High Salary List:",high_salary)
# print("Low Salary List:",low_salary)

#seperate pass and fail student list
mark=[35,80,22,67,90,28,45,76,15,55]
pass_list= []
Fail_list= []
for marks in mark:
    if marks>=35:
          pass_list.append(marks)
    else:
          Fail_list.append(marks)
print("pass_list",pass_list)
print("fail list",Fail_list)





