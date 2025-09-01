
# =============== 12/06/2025  Python Programming  ============

# print("Hello system ")
# num=10
# num1=int(input("Enter number"))

# print("This is static  number ",num)
# print(f"this is dynamic number {num1}")



# ===== 13/06/2025 ===== Data Types and Variables ==============

# Static value examples
# num1=20
# num2=20.30
# num3="Ram"
# num4='A'
# num5=True

# print(f"This is integer : {num1}")
# print(f"This is float : {num2}") 
# print(f"This is string : {num3}") 
# print(f"This is character : {num4}") 
# print(f"This is boolean : {num5}") 

# Dynamic value examples 
# num1=int(input("Enter integer value"))
# num2=float(input("Enter float value "))
# num3=input("Enter string value ")
# num4=input("Enter character value")
# num5=bool(input("Enter boolean value "))

# print()
# print(f"This is integer : {num1}")
# print(f"This is float : {num2}") 
# print(f"This is string : {num3}") 
# print(f"This is character : {num4}") 
# print(f"This is boolean : {num5}")


#================ Operators ===== 14/06/2025 =====================
# Operators are used to perform operations on variables and values , they can be classified into several types :
# 1. Arithmetic operators
# 2. Assignment operators
# 3. Comparison operators (relational operators)
# 4. Logical operators
# 5. Bitwise operators 
# 6. Identity operators
# 7. Membership operators





# Arithmetic operators are used to perform mathematical operations like addition,subtraction,multiplication,division etc.
# num1=5
# num2=2

# print(f"This is Arithmetic operator example\n")
# print(f"addition of {num1} and {num2} is : {num1 +num2}")
# print(f"subtraction of {num1} and {num2} is : {num1 -num2}")
# print(f"multiplication of {num1} and {num2} is : {num1 *num2}")
# print(f"division of {num1} and {num2} is : {num1 /num2}")
# print(f"Modulus of {num1} and {num2} is : {num1 % num2}")
# print(f"Floor division of {num1} and {num2} is : {num1 // num2}")



# Assignment operators are used to assign values to variables, they can be used with arithmetic operators as well.

# like =1
# print(f"===This is Assignment operator Example==\n")
# print(f"Initial value of like is : {like}")
# like +=10 # like = like +1
# print(f"After incrementing like by 10, value of like is : {like}")
# like -=1 # Like =like-1
# print(f"After decrementing like by 1, value of like is : {like}")
# like *=2 # like =like *2
# print(f"After multiplying like by 2, value of like is : {like}")
# like /=2 # like = like /2
# print(f"After dividing like by 2, value of like is : {like}")



# Comparison operators are used to compare two values and return a boolean value (True or False ) based on the comparison.
# num1=10
# num2=20
# # name="ram"
# print(f"This is Comparison (Relational ) Operators example")
# print(f"Is {num1} equal to {num2} ? : {num1==num2}") # name=="ram"
# print(f"Is {num1} not equal to {num2} ? : {num1!=num2}")
# print(f"Is {num1} greater than {num2} ? : {num1>num2}" )
# print(f"Is {num1} less than {num2} ? : {num1<num2}")
# print(f"Is {num1} greater than or equal to {num2} ? : {num1>=num2}")
# print(f"Is {num1} less than or equal to {num2} ? : {num1<=num2}")


# Logical operators -- this Provide a condition for more then two values , or simply work on a relational operators ,
# logical and , or , not 

# num1=10
# num2=30
# print("=== This is a logical operator example ======")
# print("Logical and operator , ",((num1==num2)and (num1>num2)))
# print("Logical or operator , ",((num1==num2)or (num2>num1)))
# print("Logical not operator , ",(not(num1>num2)))



# Membership operator 

# n=[1,2,3,4,5,6]
# print(5  in  n)  # 
# print(10 not in n ) #  


# # Id operator 

# num=10
# num1=10


# print(id(num))
# print(id(num1))











# =====  Evening 4-to-5 Batch  class  16/06/2025 ======

# print("Hello class , this is my first day here ....... to Learning a python programming ")





#======================= 17/06/2025 ===============================
# way to print multiple variables and string in print function

# print()-- Pre-define function that display passed argument  in terminal screen  as output

# num=10
# num1=20

# print("value of num  and num1 is :- ", num,",",num1)
# print(f"value of num and num1 is :- {num}, {num1} ")


# # static code 
# a=10
# b=20
# print(f"sum of {a} and {b} is:- {a+b}")

# # input()-- Pre-define function that hold dynamic value in a variable , by-default string value
# # dynamic code 
# num=int(input("Enter first number  "))
# num1=int(input("Enter second number "))

# print(f"sum of {num} and {num1}  is :- {num+num1}")




# Data types and variables 
# num1=10
# num2=10.20
# num3='a'
# num4="Ram"
# num5=True

# print("==== This is static data types value ")
# print("This is integer type value ",num1)
# print(f"This is float type value {num2}")
# print(f"This is character type value {num3}")
# print(f"This is string type value {num4}")
# print(f"This is boolean type value {num5}")


# Q. Print all data types with dynamic values 

# num1=int(input("Enter integer value "))
# num2=float(input("Enter float value "))
# num3=input("Enter character value ")
# num4=input("Enter string value ")
# num5=bool(input("Enter boolean value "))

# print("==== This is Dynamic data types value ")
# print("This is integer type value ",num1)
# print(f"This is float type value {num2}")
# print(f"This is character type value {num3}")
# print(f"This is string type value {num4}")
# print(f"This is boolean type value {num5}")



# Q. Make a dynamic calculator for two number , with proper functioning and formate.
# num1=float(input("Enter first number"))
# num2=float(input("Enter second number "))
# print(f"Submition of {num1} and {num2} is {num1+num2}")
# print(f"Subtraction of {num1} and {num2} is {num1-num2}")
# print(f"Multiplication of {num1} and {num2} is {num1*num2}")
# print(f"Division of {num1} and {num2} is {num1/num2}")


# Q. Print a Student details with dynamic value including , name , class , roll , address , 5 subject , % , and grade.



# name=input("Enter student Name !.")
# clas=input("Enter class ")
# roll=int(input("Enter roll number"))
# Hindi=int(input("Enter Hindi marks"))
# English=int(input("Enter english marks"))
# Python=int(input("Enter Python marks"))
# Sql=int(input("Enter Sql marks"))
# Java=int(input("Enter Java marks"))
# avg=(Hindi+English+Python+Sql+Java)/5

# print()
# print()
# print("===== Welcome to student report cart======")
# print(f"Student name is : {name}")
# print(f"Student class is : {clas}")
# print(f"Student Roll is : {roll}")
# print(f"Student got {Hindi} in Hindi :")
# print(f"Student got {English} in English :")
# print(f"Student got {Python} in Python :")
# print(f"Student got {Sql} in Sql :")
# print(f"Student got {Java} in Java :")
# print(f"Student got a {avg} Average ")
# print("Student got  A grade in this Semester !.... ")





#================ Operators ===== 18/06/2025 =====================
# Operators are used to perform operations on variables and values , they can be classified into several types :
# 1. Arithmetic operators
# 2. Assignment operators
# 3. Comparison operators (relational operators)
# 4. Logical operators
# 5. Identity operators
# 6. Membership operators
# 7. Bitwise operators 
# 8. Special operators 

# Arithmetic operators are used to perform mathematical operations like addition,subtraction,multiplication,division etc.


# num1=21
# num2=10

# print(f"This is Arithmetic operator example")
# print(f"addition of {num1} and {num2} is : {num1 +num2}")
# print(f"subtraction of {num1} and {num2} is : {num1 -num2}")
# print(f"multiplication of {num1} and {num2} is : {num1 *num2}")
# print(f"division of {num1} and {num2} is : {num1 /num2}")
# print(f"Modulus of {num1} and {num2} is : {num1 % num2}")
# print(f"Exponent of {num1} and {num2} is : {num1 ** num2}")
# print(f"Floor division of {num1} and {num2} is : {num1 // num2}")

# Assignment operators are used to assign values to variables, they can be used with arithmetic operators as well.

# like =1
# print(f"This is Assignment operator Example")
# print(f"Initial value of like is : {like}")
# like +=1 # like = like +1
# print(f"After incrementing like by 1, value of like is : {like}")
# like -=1 # Like =like-1
# print(f"After decrementing like by 1, value of like is : {like}")
# like *=2 # like =like *2
# print(f"After multiplying like by 2, value of like is : {like}")
# like /=2 # like = like /2
# print(f"After dividing like by 2, value of like is : {like}")
# like %=2 # like =like %2
# print(f"After modulus of like by 2, value of like is : {like }")
# like **=2 # like = like**2 
# print(f"After exponent of like by 2, value of like is : {like}")
# like //=2 # like =like//2 
# print(f"After floor division of like by 2, value of like is : {like }")



# Comparison operators are used to compare two values and return a boolean value (True or False ) based on the comparison.
# num1=10
# num2=20
# # name="ram"
# print(f"This is Comparison (Relational ) Operators example")
# print(f"Is {num1} equal to {num2} ? : {num1==num2}") # name=="ram"
# print(f"Is {num1} not equal to {num2} ? : {num1!=num2}")
# print(f"Is {num1} greater than {num2} ? : {num1>num2}" )
# print(f"Is {num1} less than {num2} ? : {num1<num2}")
# print(f"Is {num1} greater than or equal to {num2} ? : {num1>=num2}")
# print(f"Is {num1} less than or equal to {num2} ? : {num1<=num2}")


# Logical operators -- this Provide a condition for more then two values , or simply work on a relational operators ,
# logical and , or , not 
 
# num1=10
# num2=10
# print("=== This is a logical operator example ======")
# print("Logical and operator , ",((num1==num2)and (num1>=num2)))
# print("Logical or operator , ",((num1==num2)or (num2>num1)))
# print("Logical not operator , ",(not(num1>num2)))



# Membership operator 

# n=["ram","gopal",3,4,5,6]
# print(5 in n)  # true
# print("ram" in n ) # True


# Id operator 

# num=10
# num1=10

# print(id(num))
# print(id(num1))




#========== 19/06/2025 =========== Decision Making statements ==================
# Decision making statements are the fundamental concept of python that allow developer to build decision between values and operators , to build logics

# There are four types of decision making statements 
# if , else -- when we have single condition and single block of code 
# if , elif , else -- when we have multiple condition and multiple block of code 
# if , elif , else , Nasted -- when we have multiple condition and multiple block of code , with sub nasted condition
# Switch case Alternative -- When we have single condition and multiple block of code 




# If , else -- 
# age=int(input("Enter your age to verify , Voting system....... "))

# if(age>=18 and age<=100):
#     print("Welcome to Voting system , you can vote ")
    
# else:
#     print("Sorry you can't vote ......")     



# # If , elif , else - 

# marks=int(input("Enter your marks ......"))

# print("========= Welcome to Marks calculator system ...======")

# if( marks>=1 and marks<50):
#     print("You are fail , try next year ....")
    
# elif(marks>50 and marks<70):
#     print("You got B grade , need to improvement ....")
        
# elif(marks>70 and marks<=100):
#     print("You got A grade , Very Good ....")
    
# else:
#     print("Invalid marks entered ....")    
                


# # If , elif , else , Sub -condition

# age =int(input("Enter your age ..."))

# if(age>=1 and age<18):
#     print("Sorry , You can't vote ....")
    
# elif (age>19 and age<=100):
    
#     gender=input("Enter You Gender ...")
#     if(gender=="male"):
#         print("You van vote ")
#     else:
#         print("This is only Male voting system")    
# else:
#     print("Invalid Age Entered ...")        



#======== 20/06/2025 ============== Switch case   Alternatives


# print("==== Welcome to my Cafe ===========\n")
# ch=int(input("Enter 1 for Tea\nEnter 2 for Coffee\nEnter 3 for Juice "))
# print()
# if(ch==1):
#     op=int(input("Enter 1 for Small size tea (50 Rs.)\nEnter 2 for large size Tea (100 Rs.)\nEnter 3 For medium size tea"))
#     if(op==1):
#         print("Okey Dear , Your order is placed \nYou select Small size tea \nWait for 10 minutes")
#     elif(op==2):    
#     elif(op==3):
#     else:
        
            
# if(ch==2):
#     print("You select Coffee , Thank you so much ........")

# if(ch==3):
#     print("You select Juice , Thank you so much ........")  
# else:
#     print(" Exit , Thanks to visiting with us  ")    
                
                
                
                
#==== Question on the Decision making ====== 20/06/2025 ======
#Check leap year using Decision making statements 
#salary check system 
#Courses timing check , 
#Job aligiblity to verify , to get a job
#Take a user details and check , Access of a user to verify Account





# Entered Details of a user , during signup 
# my_name="Ramgopal"
# my_pass=4554
# my_id="IT30"

# print("==== Hello User , Please verify yourself here =======")
# name=input("Enter Your Name .....")
# y_id=input("Enter Your User Id.....\n")
# passs=int(input("Enter Your password ...\n"))

# if((y_id==my_id) and (passs==my_pass) and (my_name==name)):
#     print(f"Welcome dear {my_name}....")
#     print("Access Granted .....")
#     print("You can perform action on your Account....")
    
# else:
#     print(f"Welcome dear {my_name}....")
#     print("You can't Access Your Account now , Try Again ")
#     print("Thanks to use our system......")
    
    
    


# Write a python for Print student report card , take name , class , roll ,address , 5 subject marks , and print all details with Grade of a conditions 




# ============= 21/06/2025 ======= Loops ===============

# loops are used to perform operations of task with less code writing 
# Loops have three point -
#      - Starting points 
#      - Ending points (Destination)
#      - Increment / Decrement
# There are two types of loops ,
# For loop - when we have destination condition
# While Loop - when we don't have destination condition




# table =int(input("Enter value of table "))

# for i in range(1,11):
#     print(f"Table of {table} X {i} is : {table*i}")

# For loop 


# for ram in range(1,10):
#     print("Hello ",ram)
    


# for ram in range(1,11,2):
#     print("Hello ",ram)
    


# for ram in range(1,11):
#     if (ram==5):
#         print("Found")
#     print("Hello ",ram)
    
    
# for ram in range(10,0,-1):
#     print("Hello ",ram)
    
    
# Print a table of a number 

# num=int(input("Enter number ....."))
# print(f"Table of {num} is:-")

# for i in range(1,11):
#     print(f"{num} * {i} = {num*i}")

# Check a number is prime or not 
# check divesiblity of a number
# print if number is equal then print yes
# in three number which one is grater number    

#================= 23/06/2025===================

# While loop ---
# password=1234
# pin=0
# while(password!=pin):
#     pin=int(input("Enter your pin to verify , ATM system........"))
#     if(pin!=1234):
#         print("Dear user , your Access is Denied ....")
#         print(f"{pin} wrong , Try again ....")
#     else:
#         print("Dear user , Your access is granted .......")
#         print(F"{pin } is correct , Enjoy your Account")

# print("Thanks to visiting our ATM System ...........")             







# result=int(input("Enter first number"))

# while True:
#     op=input("Enter operator and , = if exit ")
    
#     if op=="=":
#         break
#     number=int(input("Enter next number"))
    
#     if op=="+":
#         result+=number
#     elif op=="-":
#         result-=number
#     elif op=="*":
#         result*=number
#     elif op=="/":
#         if number!=0:
#             result/=number
#         else:
#             print("Number is not divide by zero")
#     else:
#         print("Invalid operations")
        
# print(f"Thanks to use our projects ,  , your output is :{result}")                                




# ====== 24/06/2025 ====== Test ==================================

# Q 1. What is data types and variables , explain with code.  ?
# Q 2. What is for loop , explain with code. ?
# Q 3. What is while loop , Explain with code. ?
# Q 4. What is decision making statements , explain with code .(Any two ) ?
# Q 5. Write down code for , check number is prime or not ? 




#=========== 25/06/2025 ===== List , Tuple , Set , Dictonary ==============(How to store multiple values in single variables )

# List - It is a collection of items , which can be store  different data types , it is mutable (changeable) and  return values .
# We can access element of list using indexing (Address), by default with  0 

# n=[1,2000,34,54,12,876,43,1]  #-- same types value 
# n1=["ram",78,345.567,True ,98,"gopal"] #-- different types values 

# # to access a single element 
# print("This is first element :",n[0])
# print("This is firs1 element :",n[1])
# print("This is firs2 element :",n[2])
# print("This is firs3 element :",n[3])
# print("This is firs4 element :",n[4])
# print()

# # To access a entire element 
# for i in n:
#     print(i)
# print()
# # To access entire list     
# print(n)       


# my_list1=["ram","gopal","ji","om","okey","jiii", "syam"]
# print("====== List operations ====")
# print()
# print("This is last element ",my_list1[-1])    #last element
# print()
# print("Sub element ",my_list1[2:6])   #two -- fifth element (sub-list)
# print()
# my_list1[1]="gopal prajapati"   # update in index 
# print("After Update ",my_list1)    # without update
# print()
# my_list1.append("omm")           # add in last 
# print("After append ",my_list1)    # without update
# print()
# my_list1.insert(2,"rohit")     # add in index
# print("After insert ",my_list1)    # with update
# print()
# my_list1.remove("ji")         # remove from index
# print("After remove ",my_list1)    # with update
# print()
# my_list1.pop()  
# print("After Pop",my_list1)    # with update
# print()
# my_list1.pop()  
# print("After Pop",my_list1)    # with update
# print()







# An ordered , immutable(Unchangeable) sequence of items , it is use () to store elements

# print("============  26/06/2025  === Tuple example ============")
# number=(1,2,3,4,5) 
  
# color=("red", "green", "blue","red","syan","yellow","red")
# name=("ram", "gopal")
# combine =(1,"ram",45.33)
# print(color[0]) # To access single element 
# print(color[1])
# print(color) # to access entire tuple 
# for i in color: # to access all elements
#     print(i)  
# # print("===== Operations on tuple ==========")
# com=color+name  # combine tow or more tuples
# print(com) 
# index=color.index("red")  # find indexting of tuple element
# print(index)
# s=com[1:4]  # sub tuple 
# print(s)
# count=color.count("red")  # count element in tuple 
# print(count)
# repeated=color*3 # multiply multiple tuples
# print(repeated)
    
    

# ======== dictionary ==== 27/06/2025
# A collection of key and value pairs , dictionaries are defined using curly braces {} to store elements 

# student={
#     "first_name":"Ram",
#     "second_name":"gopal",
#     "course":["c++","python","java"],
#     "class":"1st year",
#     "roll":29
# }
# print(student)
# for i,value in student.items():  # using for loop 
#     print(f"{i} :- {value}")
# print()  
# # print(student)
# print(student["first_name"]) #  accessing value using key
# # print(student)  # entire dic print
# student["first_name"]="gopal prajapati"  # update values
# for i,value in student.items():  # using for loop 
#     print(f"{i} :: {value}")
# # print(student)

# student.clear()  # delete entire dic(empty ) 

# print(student)
# del student    # remove dic



# my_set={1,3,4,5,6,7,5,4,3,2,1} #========= 27/06/2025
# # #  only same type of data  and arrange all element in unordered form) number set (contains unique element  
# print(my_set)  # print entire set 
# color={"red","green"}  # string type set
# print(color) 
# print("red" in color)
# color.add("yellow") # add single element
# print(color) 
# color.update(["blue", "brown"]) # add multiple element 
# print(color)
# color.remove("red") # remove element 
# print(color)
# color.clear() # clear entire element 
# print(color)
# print("red" in color) # check element in set 
# for i in color:  # print all element in set 
#     print(i)

    
    
    
# Write down a python program for , Electronic shop have multiple items and categories and so on , so make a editable dic. and set  for that .


# my_shop={
#     "item_name":"TV",
#     "item_worrenty":"2 years",
#     "item_price":32000,
#     "item_quantity":1,
#     "item_branding":"soni",
#     "item_model":["v1","v2","v3"]
# }

# for i,j in my_shop.items():
#     print(f"{i} :- {j}")
    
 
 
# n=[]
# size=int(input("Enter Array size .."))
# for i in range(size):
#     val=input("Enter Array elements...")
#     n.append(val)
# print(n)    



#============= 28/06/2025===== Arrays ===================
# Array is a user define data type , which store similer types of data into contigious memeroy location . we can access Array data element using indexing(Address ). in python Array looks like List 
# There are two types of Arrays 
# One-Dimensions ---- into single list
# Two-Dimensions ---- into double list 

# print("========== One-Dimensional Array ==========")

# student_names = ["Ram", "Sita", "Geeta"]
# student_details=[1,2,3,4,5]
# print(student_details)

# print(4 in student_details)
# print(len(student_details))
# print("Static Student Names:", student_names)
# print("Static Student Names:", student_details)

# Dynamic values (entered by user)

# dynamic_names = []

# n = int(input("Enter number of students you want to add: "))

# for i in range(n):
#     name =input(f"Enter name of student {i+1}: ")
#     dynamic_names.append(name)
    
# print("Dynamic Student Names:", dynamic_names)




 # write a dynamic Array for number values
# # Common functions on 1D list
# print("Total Students:", len(student_names + dynamic_names))
# print("First Student:", student_names[0])
# print("Sorted Names:", sorted(student_names + dynamic_names))
# print("Is 'Ram' in list?",   "Ram" in student_names)



# dynamic_set ={1}

# n = int(input("Enter number of students you want to add: "))

# for i in range(n):
#     name = input(f"Enter name of student {i+1}: ")
#     dynamic_names.aad(name)
# print("Dynamic  set Student Names:", dynamic-set)


# print("\n========== Two-Dimensional Array ==========")
# Static 2D Array
# marks_static = [       
#     [85, 90, 95],  
#     [80, 70, 75],  
#     [88, 77, 66] ]  
# print(marks_static) # to entire array
# print("Static Marks (3 subjects):")
# print(marks_static[0][0]) # to single element 

# for i,j in enumerate(marks_static):
#     print(f"{i}: {j}") # to entire element of array
    
# print(marks_static[1][1])    
    
    
    
# #====================================================================
# # # Dynamic 2D Array
# marks_dynamic = []
# n=int(input("Enter row value "))
# n1=int(input("Enter column value"))

# for i in range(n):
#     print(f"\nEnter marks for Row:{i}")
#     subjects = []
#     for j in range(n1):
#         mark = int(input(f"Enter value of row {i+1}: and column {j+1} "))
#         subjects.append(mark)
#     marks_dynamic.append(subjects)
    
# print(marks_dynamic)    

# # #
# print("Dynamic Marks (3 subjects):")
# for ram , gopal in enumerate(marks_dynamic):
#     print(f"Indexing {ram} values{gopal} ")

# # Functions on 2D list
# def average(marks):
#     return round(sum(marks)/len(marks), 2)

# for i in range(n):
#     print(f"Average marks for {marks_dynamic[i]}:", average(marks_dynamic[i]))


#============ 30/06/2025 ======================

# Dynamic_name = []
# n=int(input("Enter row value "))
# n1=int(input("Enter column value"))


# for i in range(n):
#     print(f"Enter Lables of {i+1}")
#     names=[]
#     for j in range(n1):
#         lable=input(f"Enter Lables for {n} like Names , class etc  ")
#         names.append(lable)
#     Dynamic_name.append(names)
    
# for i , j in enumerate(Dynamic_name):
#     print(f"Index-{i} Values {j}")        
    
    
    
    


# Write a python project for , Display Student report card with 12th stantared , including 5 subject marks , students details name class roll , all subject marks and average mark , assign grade with marks below 35 fail , 36-50 b grade etc , and display all necessary details of a students     









#========= Function === 01/07/2025  ====================
# functions in python ---- It is a block of code , that is use to reusability of code and make program efficient , suppose we have same task to perform , multiple time with different values , so we are going with function. Function define one time and use multiple time .we use "def" keyword to define function in python

# Types of function 
# --- with parameter with return type
# --- without parameter without return type
# --- with parameter without return type
# --- without parameter with return type



# def student_details(name , clas, roll , address , school):
#     print()
#     print(f"======Student report card of {name} ========")
#     print()
#     print("Student name is :",name)
#     print("Student class is : ", clas)
#     print("Student roll number is : ",roll)
#     print("Student address is ", address)
#     print("Student school is ", school)
#     print()
# student_details("Ram","4th Year",30,"Indore", "DPS")
# student_details("gopal","4th Year",30,"Indore", "DPS")
# student_details("rohit","4th Year",30,"Indore", "DPS")
# student_details("shyam","4th Year",30,"Indore", "DPS")










# def ram():
#     print("This is without parameter without return type")
# def ram1(n):
#     print("This is with parameter without return type ") 
#     print("This is ",n)
# def ram2():
#     print("This is without parameter with return type")  
#     return 
#     print("This is line")
# def ram3(n,n1):
#     print("This is with parameter with return type")  
#     print(n+n1) 
#     return

# ram()    
# ram1(5)
# ram2()
# ram3(4,5)
     

# def students(name,roll,classs,marks):
#     print("========== student details=========")
#     print(f"my Name is : {name}")
#     print(f"my Class is : {classs}")
#     print(f"my Roll is : {roll}")
#     print(f"my Marks is : {marks} \n")
    
# students("ram",29,"1st year",98) 
# students("Ansh",20,"2nd year",99) 
# students("Yashkirti",25,"1st year",95)    
# students("Kuldeep",22,"3rd year",91)
# students("Abhiroop",88,"1st year",99) 
# students("krishna ",67,"final year",76)  
 
    
      
    
#  using functions ----Write a python project for , Display Student report card with 12th stantared , including 5 subject marks , students details name class roll , all subject marks and average mark , assign grade with marks below 35 fail , 36-50 b grade etc , and display all necessary details of a students     
    
    #==== we have done without 
    
# def students_details(name , classs , roll, hindi,english, social , python , sql):
#     av=(hindi+english+social+python+sql)/5
#     print("\n")
#     print("=========== Welcome to student report card system=================")
#     print("\n")
#     print(f"Student name is === {name}")
#     print(f"Student class is === {classs}")
#     print(f"Student roll is === {roll}")
#     print(f"You got a {hindi} in hindi")
#     print(f"You got a {english} in English")
#     print(f"You got a {social} in Social")
#     print(f"You got a {python} in Python")
#     print(f"You got a {sql} in SQL")
#     print(f"You got {av}%")
#     if av<35:
#       print("You are fail ! , try next year")
    
#     elif av>36 and av<50:
#        print("You got a C Grade !")    
#     elif av>50 and av<70:
#        print("You got a B Grade !")    
#     elif av>70 and av<100:
#        print("You got a A Grade !, Very good")    
#     else:
#        print("Invalid Marks !")
       
# students_details("Ramgopal","1st year","It20",87,98,78,87,98)
# students_details("Ram","1st year","It20",87,98,78,87,98)
# students_details("gopal","1st year","It20",87,98,78,87,98)
# students_details("iam","1st year","It20",87,98,78,87,98)
# students_details("okey","1st year","It20",87,98,78,87,98)

    
    
    
    
    
# Questions =======
# calculate sum of n natural number
# calculate sum of element of array 
# Reverse array element 
# average of array elememt 
# student report card using function for multiple students     
    
    
#======== Slicing ======== 02/07/2025========================
# n=[1,2,3,4,5,6,7,8,9]

# print("Actual Array is :", n)
# print("Revers Array is : ",n[::-1])


# name="RAMGOPAL"
# print("Acutal name is ", name)
# print("Reverse name is ", name[::-1])



#================= 03/07/2025=========================
# Write a function for check number is prime or not 




#====================== 03/07/2025  jumping stataments =========
# jumping statement are the control the flow of a program or transefer one part to other part of a program


# print("========= return example =========")
# def ram():
#     print("This is return example , before return keyword")
#     return
#     print("This is return example")
#     print("dfghjk")
    
# ram()    

# print("======== break example============")
# for i in range(1,11):
#     if(i==5):
#         print("program stop at ",i)
#         break
#     print("Program running",i)    
    
    
# print("========== continue example=========")    
# for i in range(1,11):
#     if(i==5):
#         print("program switch at ",i)
#         continue
#     print("Program continue ",i)    


    
    
# Write a python code for check , if user get unknown name , program stoped 
# Write a python code for , If sheet full then program  then allow next sheet  
# Write a python function for , check break, continue and return keyword in a single code 







#===================== *Args and **kwargs =========== 04/07/2025 ============
# It is a method that allow developer to assign multiple perameter in function without any limitations

# def total_price(*ram):
#     total=0
#     for i in ram:
#         total+=i
#     return total   

# result=total_price(10,10,20,23,45,67) 

# result1=total_price(10,10,20,23) 

# result2=total_price(10,10,20,23,45,67,45,23,10,23,45,34,23,56) 

# print(f"Result is  {result}  \nSecond result is {result1} \nThird result is {result2}")
# print()
# print()






# #================================

# def prepare_order(order_num, *items):
#     print(f"Preparing order \n#{order_num}")
#     for i in items:
#         print(f" {i}")
        
# prepare_order(101,"Burger","Fries","coke","ice-cream")   
# prepare_order(102,"Burger","Fries","coke","ice-cream","pizza","biryani")        

# # ========================





# def product(*num):
#     result=1
#     for i in num:
#         result*=i
#     return result
# print(product(12,23,34,45))
# print(product(23,34,45,56,67,78,8,9,32))







# def create_user_profile(**kwargs):
#     profile={}
#     for key , value in kwargs.items():
#         profile[key]=value
#     return profile

# user1=create_user_profile(name=["ram","gopal"],age=25)
# user2=create_user_profile(name="ramgopal",age=25,occupation="Developer",state="MP")    
# user3=create_user_profile(name="gopal",age=25,occupation="engineer",gender="male",city=["indore","delhi","bhopla"])   
# print(user1)  
# print(user2)  
# print(user3)  






# def congigure_product(**spaces):
#     print("Product congigurations :")
#     for key, value in spaces.items():
#         print(f"{key} : {value}")
        
# print(congigure_product(color="red", storage="256GB", warranty="2 year",waterproof=True,name="ram") )


# #   combine for both 
# def register_for_event(event_name,*attendees, **preferences):
    
#     print(f"Registration for {event_name}")
#     print(f"Attendees :{' ,'.join(attendees)}")
#     print(f"Prefrences:")
#     for pref , value in preferences.items():
#         print(f"_{pref} : {value}")


# register_for_event("Tech conference ", "ram","gopal","om",seating="front row", dietary_restriction="vegetarian",accessibility_needs="wheelchair access")




# def electronic_shop(shop_name, *employee , **items_o):
#    print(f"Best Electronic shop name is :- {shop_name}")
#    print(f"Employees :{employee}")
#    print(f"Items list is :")
#    for key , value in items_o.items():
#         print(f"{key} : {value}")
        
# electronic_shop("samyak electronics shop","Ram","gopal",laptop=["HP","DELL","MACBOOK","ASUS"], pirce="40000", warrenty="2 year",size="14 Inch")  





#=============================== 05/07/2025 =======================================

#============= Test ==============================
#Q 1. What is function and its types, with code  ?
#Q 2. What is *Args and **Kwargs , with code ?
#Q 3. What is operators , with code ?
#Q 4. What is decision making statements , with code ?
#Q 5. Jumping statements , with code ?





#========07/07/2025 ======== Lambda function code ======================================

#lambda functions--- lambda functions is also called as a anonymous function are small one line functions that are defined without name .

# def add(num1,num2):
#   print(num1+num2)
  
# add(10,20)  

# add1= lambda a,b:a+b
# print(add1(10,20))




  
# def add (n):
#   print(n*10)
  
# result =add(10) 
# print(result) 


#variable = lambda X: expression (work)

# result=lambda x:x*30
# print(result(10))
  
  
# square= lambda x:x*x  
# print(square(10))

# quebe=lambda x: x*x*x 
# print(quebe(5))


#===================== 08/07/2025===============================
# names=["Ramgopal", "Rohit","Gopal","Shyam"]

# lower_name=list(map(lambda name: name.lower(), names))
# upper_name=list(map(lambda name: name.upper(), names))

# print(lower_name)
# print(upper_name)


# products=[ {'name':"laptop",
#             'price':1200  },
#           {'name':"tablet",
#            'price':300},
#           { 'name':"smart phone",
#            'price':800  },
#            { 'name':"My phone",
#            'price':50000  } 
#         ]
# sorted_product_desc=sorted(products,key=lambda x:x['price'],reverse=True)
# print(sorted_product_desc)



#================== file handling =========== 09/07/2025================
# # create a file 
# ram =open("ramgopal.txt","x")
# print("File created successfully...........")
# # -----------------
# f=open("File_name.txt","w")
# f.write("Hello this is my operations with write only....\n")
# f.write("Second this is my operations with write only....\n")
# f.write("third this is my operations with write only....\n")
# f.write("Hello this is my operations with write only....\n")
# f.write("Second this is my operations with write only....\n")
# f.write("third this is my operations with write only....\n")
# print("Data written successfully.....")
# # # #-----------------

# # # #read data into files 
# f=open("File_name.txt","r")
# # print(f.read(100))   #--Read size words
# # print(f.readline())  #-- Read single line 
# print(f.readlines()) #--Read entire lines 
# #-----------------

# #Append data into files
# f=open("File_name.txt","a")
# f.write("new ramgopal ......\n")

# print("Data append successfully....")

#-----------------







# Normal code 

# num="ee"
# print(f"Multiplication table of {num} is :-")

# for i in range(1,11):
#   print(f"{num} X {i} = {num*i}")
  
# print("MY IMP Work here")  
  
  
  
# with exception handling   
# num=input("Enter table value")

# print(f"Multiplication table of {num} is :-")

# try:
#  for i in range(1,11):
#      print(f"{int(num)} X {i} = {int(num*i)}")
       
# except Exception as p:
#   print(p)  
 
# print("Some important work here")
# print("Program End...........")  



# num=input("Enter table value")

# print(f"Multiplication table of {num} is :-")

# try:
#  for i in range(1,11):
#      print(f"{int(num)} X {i} = {int(num)*i}")
     
     
# except Exception as h:
#   print(h)
#   print("Sorry some error occur") 
   
# print() 
# print("Some important work here")
# print("Program End...........")  



# num=input("Enter table value")
# print(f"Multiplication table of {num} is :-")

# try:
#  for i in range(1,11):
#      print(f"{int(num)} X {i} = {num*i}")  
# except:
#   print("Invalid Input by user ....") 
   
# print() 
# print("Some important work here")
# print("Program End..")



# num=input("Enter table value")

# print(f"Multiplication table of {num} is :-")

# try:
#  for i in range(1,11):
#      print(f"{int(num)} X {i} = {num*i}")  
# except ValueError: #
#   print("Invalid Input by user ....") 
   
# print() 
# print("Some important work here")
# print("Program End..")



# try:
#   num=int(input("Enter number"))
#   a=[5,6]
#   print(a[num])

# except ValueError:
#   print("Wrong number entered")
  
# except IndexError:
#   print("Index error occur") 

# except :
#   print("some error ")  
  
  
# print("Some imp work here .......")   





# ============= 11/07/2025 == Scop of a variable ======

# Measure , life- time of a variables , 
# Local variables  -- Access only in block of code or inside the function
# Global Variables  -- Access anywhere in the program 

# name="Ramgopal " # this is a global variable 

# def ram(name1):
#   roll=20     # Local variable 
#   print("My name is : ",name) 
#   print("Roll number is: ",roll)
  
# ram("Gopal")
# print(name) 
# print(roll)   # Can't access outside function

# ram(name)
# print("Name is ",name)   # Can Access 

# def ram1(name1):  # This is local Variables
#   print("My name is : ",name1)
  
# print("Name is ", name1) # Can't Access 









#======== Random Modules in python  11/07/2025 =========
# Random function give values on the bases of unknown values
# Random - random values
# Randint(5, 10)- random value between 5-10
# choice (list name)- random value inside list etc.

# import random as r 
# # print(r.random())

# print(r.randint(1000,9000))

# print(r.randrange(100,1000))

# l =["ram", "gopal", "syam","om","yashi","rohit"]
# print(r.choice(l))

# print("==== welcome to OTP Generate system====")
# print(F"Your OTP is :- {r.randint(1000,9999)}")




 #Math Module in python ------ 14/07/2025 =================

# Math function is a pre-define module that provide diffrent diffrent function to perform mathematical operations on data values 

# import math as m 
# # Number of a Square
# print("This is Sqrt function example ")
# print(f" Square is {m.sqrt(64)} of {64} ")
# print(f" Square is {m.sqrt(25)} of {25} ")
# print(f" Square is {m.sqrt(36)} of {36} ")
# print(f" Square is {m.sqrt(30)} of {30} ")
# print()
# print()


# # Number of a ceil 
# print("This is ceil function example ")
# print(f"This is ceil value  {m.ceil(-10.35)}")
# print(f"This is ceil value {m.ceil(10.35)}")
# print(f"This is ceil value {m.ceil(100.3435)}")
# print(f"This is ceil value {m.ceil(50.01)}")
# print()
# print()

# # Floor of a number 
# print("This is floor function example ")
# print(f"This is floor value {m.floor(-10.35)}")
# print(f"This is floor value {m.floor(10.35)}")
# print(f"This is floor value {m.floor(100.35)}")
# print(f"This is floor value {m.floor(50)}")
# print()
# print()


# # Power of a number 
# print("This is power function example")
# print(f"Power of a number is  {m.pow(2,3)}")
# print(f"Power of a number is  {m.pow(-2,3)}")
# print(f"Power of a number is  {m.pow(24,13)}")
# print(f"Power of a number is  {m.pow(5,3)}")
# print()
# # print()

# # Fabs of a number 
# print("This is Fabs function example ")
# print(f"This is Fabs values {m.fabs(-10.67)}")
# print(f"This is Fabs values {m.fabs(-10.67)}")
# print(f"This is Fabs values {m.fabs(80.67)}")
# print(f"This is Fabs values {m.fabs(0.67)}")
# print()
# # print()

# # Factorial value of a number 
# print("This is Factorial function example ")
# print(f"This is factorial value of a number {m.factorial(2)}")
# print(f"This is factorial value of a number {m.factorial(10)}")
# print(f"This is factorial value of a number {m.factorial(7)}")
# print(f"This is factorial value of a number {m.factorial(5)}")
# print()
# print()

# # Sin function 
# print("This is sin function example ")
# print(f"This is sin value of {m.sin(90)}")
# print(f"This is sin value of {m.sin(m.radians(90))}")
# print(f"This is sin value of {m.sin(m.radians(30))}")
# print(f"This is sin value of {m.sin(m.radians(45))}")
# print()
# print()


# # cos function 
# print("This is cons function example ")
# print(f"This is sin value of {m.cos(90)}")
# print(f"This is sin value of {m.cos(m.radians(90))}")
# print(f"This is sin value of {m.cos(m.radians(30))}")
# print(f"This is sin value of {m.cos(m.radians(45))}")
# print()
# print()

# # ten function 
# print("This is ten function example ")
# print(f"This is sin value of {m.tan(90)}")
# print(f"This is sin value of {m.tan(m.radians(90))}")
# print(f"This is sin value of {m.tan(m.radians(30))}")
# print(f"This is sin value of {m.tan(m.radians(45))}")
# print()
# print()

# # Log function
# print("This is log function example ")
# print(f"This is log value of {2} number is : {m.log(2)}")
# print(f"This is log value of {12} number is: {m.log(12)}")
# print(f"This is log value of {20} number is: {m.log(20)}")
# print(f"This is log value of {1} number is: {m.log(1)}")




#============================== 14/07/2025  ================
# Decorators - decorators in python are a powerful and flexible way to modify or extend the behavior of function or methods without altering their actual code .
# They are essentially function that take another function as an argument , add some functionality , and return a new function with enhanced capabilities.

# A decorators is a function that can modify the behavior of another function or method . It is often used to add functionality to function or method dynamically 




# def great(a):
#     def myf():
#         print("Good Morning dear ...")
#         a()
#         print("Thanks to visiting with us ...")
#     return myf
# @great  # @decorator_name
# def ram():
#     print("Hello this is Ram")


# ram()   
# print()
# print()  
# ram()   



# def ok():

#   print("Good Morning dear ...")
  
# def ok1():
#   print("Hello This is Ram")
  
# def ok2():
#   print("Thanks to visiting with us .....")    

# def ok3():
#   ok()
#   ok1()
#   ok2()
  
# ok3()  






#========== Slicing in python =========== 14/07/2025 ==========  
# It is a method to reverse  list , and string without creating external logic   

# How to reverse Array
# n=[1,2,3,4,5,6,7] 
# n1=n[::-1]
# print("Actual Array is : ",n)
# print()
# print("Reverse Array is : ",n1)
# print()
# # #  How to Reverse String
# name="ramgopal"

# print("Actual Name  is : ",name)
# print()
# print("Reverse Name  is : ",name[::-1])
# # How to reverse Loop
# for i in range(10,1,-2):
#   print(i)



#======================== 15/07/2025====================
# Virtualization -----  Virtualization is the Process to build a same configration and features of software and hardware in out local system ,
#- mainly used for , create multiple operating system or high software and their application to freely used 



#===================== 16/07/2025 ==============================
# pip , package installer for python -- It is pre-build method that provide way to install python modules .
# like Pandas, numpy etc

# pip install numpy , or pip i numpy .
# pip install  -g numpy  or pip i -g numpy

# import numpy as np 
# print(np.array([1,2,3,4,5]))










#=============================== 16/07/2025 ==============================

  
#==========   Threading in python ==============================
# Threads in python , often referred to as multithreading , enable the execution of multiple independent sequences of instructions within single program  

# import threading  as t
# import time
# def task(name, delay):
#   print(f"Thread {name} starting .....")
#   time.sleep(delay)
#   print(f"Thread {name}  Finished ..")
#   time.sleep(10)
  
# thread1=t.Thread(target=task,args=("one",12))
# thread2=t.Thread(target=task,args=("Two",8))
# thread1.start()
# thread2.start()

# thread1.join()
# thread2.join()

# print("Main Thread , all thread finished ....")  



# import threading  
# import time
# def boil_water():
#   print("Boiling water for Tea.......")
#   time.sleep(15)
#   print("Water is boiled , Tea is ready ")
#   time.sleep(5)
  
# def Toast_bread():
#   print("Toasting bread.....")
#   time.sleep(10)
#   print("Bread toasted ...")
  
# def nasta():
#   print("Nasta is ready to cook .....")
#   time.sleep(25)
#   print("Nasta is ready .")
  
  
# tea_thread=threading.Thread(target=boil_water)
# toast_thread=threading.Thread(target=Toast_bread)
# nasta_thread=threading.Thread(target=nasta)

  
# tea_thread.start()
# toast_thread.start()
# nasta_thread.start()

  
# tea_thread.join()
# toast_thread.join()
# nasta_thread.join()


# print("Breakfast is ready........")  



#=====   oriented programming language ====17/07/2025============

# object oriented programming language is the fundamental concept of developing high level software and applications 
# It is follow real world related things to build a software 
# Easy to undarstand about high level software and applications 

# class and object 
# constructor 
# Destructor 
# Inheritance 
# Polymorphism 

# class - class contains data member(vairables) , member function(functions), constructor , destructor only .

# Object - Object is created for accessing of data member and member function of class , we can create multiple object of a single class , without creating object , we can't access data member and member function (properties) of a class .

# Constructor is create bydefault when object is created , it is assgin memory of a data member and member function of class 

# note --- function inside class called method/ member function
# note --- function outide class called function

# Destructor - is created bydefault when destroyed object , or it relies the memory of a object 

# Inheritance is the process to inheit base class (parent) properties into child class (drived class), for Reusability of code or protect code to unauthorized class

#polymorphism mean same name with diffrent features 

# Two types of polymorphism --- a ) : Compile time polymorphism-                                        --function  overloading

                              # b ) : Runtime polymorphism 
#                                       -- function overriding
#                                        -- operator overloading
#                                        -- virtual function


 
        
        


# class ram:
#     name="ramgopal"
#     def r(self,myname):
#         print("this is function")
#         print("My name is ",myname)
#         print("name :",self.name)
        
        
# obj=ram()
# obj1=ram()
        
# print(obj.name)
# obj.r("Gopal")        
# print()
# print(obj1.name)
# obj1.r("syam")  













# Samyak computer classes-------- Visualization dashboard( power bi)

# ======data ======

# student table -----
# studentname, course, totalfees, paidfees , balancefees, durationofcourse, batchnumber, batchtime, trainername, trainertaring , coachingrating studenttestmarks,
# Trianer table -----
# Trainername, trainerid,courses,batchtime, batch,salary , joiningdate, trainerrating  
# Hr table  ----
# hrname, hrid, employessdetails , employesssalary, 
# counsler table ---- 
# counselername, counseleerid, course, studentdetails , feesstructure , coursesdetails, leads , inrollment, 
# maintance table ----
# allsalarys, alldepartment,electricitybill, rent, cleaning, hrsalary, trainersalary, staffsalary, 
# points   -- mujhe dekhna hai , courses me kitne bache hai , konsa trainer hai , ik trainer ke pass kitne bache hai , trainer me se salary kiski jada kiski kam hai , konse trianer ki jada rating mili hai , kitne employee or staff hai , total fees kitni hai , kitni remaning hai total , kitni paid hai tootal , , course ki fees kitni hai , average , totoal , duration dekhna hia her course ke according , student ka performance dekhna hai her courses me alag alag , coaching kitne profit me chal rha hai ye dekhna hai , kis department me kitna kharch hoo rha hai ye dekhna hia , bill , rent and so on , and or khud se 5 suggestion dena hai , ----- give me 200+ data for each table entrys and  and give me all in csv formate , and give me steps which chart or visual is use , which column is drag , why and purpus of this visual , step by step , first give me all table  data and then give instruction 