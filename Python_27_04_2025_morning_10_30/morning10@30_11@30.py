# basic syntax and data types
#           variables and namn vonventions
#           primitive data types (float int bool str)
#           collections (list tuple set dict)
#           type conversion and type checking
          
# control flow structures
#           if elif else 
#           looping(for while )
#           jumping (break , continue pass)
#           ternary operator and comprehension
          
# functions
#          4 type of functionvairable scope (globle local nonlocal)
         
# oops

# error handling
#         tyr , except , else ,finally
        
        
        
        

# --------------intermediate python concepts
# file handling
#         reading writing binary fieldsets 
#         context manageres(with statmenet)
#         workign with csv , json 
#         path os.path pathlib
        
# modules and packages
#        modules File 
#        --init--.py 
#        virtual Environment
       
# functional programming 
#        (map(), filter(), reduce())
#        generators and yield keyword
       
# advance datastructure 
#        namedtuple.defaultdict,counter
#        linked lists , stack , queues 
       


# -------------------------- Advance python topics
# concurrency and parallelism
# metaprogramming
# memory managment
# performance optimization
# python internals


# ------------- expert level python 

# design patterns
# networking
# testing and debugging
# data science essentails
# oython c ectensions
# modertn python features 






#------------------------------------------------------------------------------------
#Batch started from 26_04_25
# basics of python 
# variables and datatypes
# syntax and explanation of python
# operators and decision making 
# data types and operations 
# these topics have covered already 
#======================================================================

# functions                    ***
# loops                        ***
# Arrays and string            ***
# modules and library          ***
# jumping stetments            ***
# class object                 ***
# arcs and carcs               ***
# virtualization              ***
# pip , python environment    ***
# Decoratores 
# dict and other types of data types 
# file handling , and Exception handling
# Random modules 
# Math Modules
#Slicing





#================ 27/04/2025===================================
# explanation of simple program
# assign a question


#=============== take basic demo 28/04/2025============================================
# write a python program that take input from the user and check - if pin is true then access services 


# pin =int(input("Enter the pin number "))
# if(pin==234):
#     print("Access to the services")
# else:
#     print("You don't have access to services")    



#=================== functions 28/04/25==================================

    
# Function is a block of code or user define data type , which is used for code Re-usablility . There are two types of function ,
# 1. User define function
# 2. Pre-define function

# Let understand User define function - there are four categories of a function 
# with parameter with return type 
# with parameter without return type 
# without parameter with return type
# without parameter without return type



# def ram(num1,num2):
#     print("Hello this is a function ")
    
#     print("Sum is:", num1+num2)
    
# ram(2,3)
# print("Our work") 
# ram(5,7)
# print("Our work")   
# ram(7,3)
    

# def ram():
#     print("Welcome to the new classes")
#     print("This is a example of function")
#     print("Below  a 1000 line of code ")
    
# ram()      
# print("this is a first line ")
# print("This is second lje ")
# ram()
# print("This is second lje ")
# ram()


# write a function that display addition of two numbers 
# def add(num,num1):
#     print("Sum is :", num+num1)
    
    
# add(12,34)
# add(127,346)
# add(1627,3546)




# def add():
#         a=int(input("Enter first value"))
#         b=int(input("Enter second value"))
#         print("Sum is :",a+b)
        
# add()   
# add()        
# add()        

# write a python function that print all types operators 
# write a python function that check a number is prime or not 
# write a python function that define all types of function   

 
#==================== 29/04.25 Loops  ======================================================




# i am data Analytics expiert so , give me 20+ sql real senario based question so , i can pracitce and improve my knowledge , with query 




# n=int(input("Enter n value "))
# for ram in range(1,11):
#     # print(f" table of  {5} * {ram} is = {5*ram}")
#     print(f" table of  {n} * {ram} is = {n*ram}")
    




# for i in  range(0,10):
#     print(i)   

# n=5
# for i in range(n+1,100,10):
#     print(i)

# for i in range(10):
#     print(i)



# n=int(input("Enter the table value"))
# n=7
# for i in range(1,11):
#     print(f'the Table of {n} * {i} is :{n*i}')
#     if(n*i==49):
#         print("Valued fined")




# for i in range(1,11):
#     print(f'the square of {i} is :{i*i}')



    
# student=['ram','gopal','ji']

# for i in student:
#     print(f'pen give to {i}')   
#     print(f'pen give to {student}')    
     
     
     
     
# n=int(input("Enter Transactions !"))
# for i in range(1, n+1):
#     f=input(f'enter the Amount  of {i}')
#     print(f'Added {f} to you account')




# password=1234
# attempt=0

# while attempt != password:
#     attempt=int(input("Enter ATM pin"))
#     if attempt !=password:
#         print(f"Wrong pin :{attempt} . try again")
#     else:
#         print(f"Wright pin {attempt} , Access Granted ")    
    
# print("Thanks to visiting with us ....")        




# result=int(input("Enter first number"))

# while (True):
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
        
# print(f"Thanks to use our project ,  , your output is :{result}")                                






# # ch =""
# while ch!="exit":
#     print("Enter 1 for Tea\n enter 2 for tea\n otherwise enter exit")
    
#     ch=input("Enter your choice")
    
#     if ch=="1":
#         print("edtrfgyh")
        
#     elif ch=="2":
#         print("sxrdcfvgb")
        
#     else:
#         print("sexdrcfgvbh")    

# print("Thank you for visiting")
    
    
    
    
    
    
#================= 30/04/25   Arrays and string =====================================    




# print("========== One-Dimensional Array ==========")
# student_names = ["Ram", "Sita", "Geeta"]
# student_details=[1,2,3,4,5]
# print(4 in student_details)
# print(len(student_details))
# print("Static Student Names:", student_names)
# print("Static Student Names:", student_details)
# # Dynamic values (entered by user)

# dynamic_names = []
# n = int(input("Enter number of students you want to add: "))
# for i in range(n):
#     name = input(f"Enter name of student {i+1}: ")
#     dynamic_names.append(name)
# print("Dynamic Student Names:", dynamic_names)

# # Common functions on 1D list
# print("Total Students:", len(student_names + dynamic_names))
# print("First Student:", student_names[0])
# print("Sorted Names:", sorted(student_names + dynamic_names))
# print("Is 'Ram' in list?",   "Ram" in student_names)



# print("\n========== Two-Dimensional Array ==========")
# Static 2D Array
# marks_static = [       
#     [85, 90, 95],  # Ram
#     [80, 70, 75],  # Sita
#     [88, 77, 66]   # Geeta    
# ]             
# print(marks_static)
# print("Static Marks (3 subjects):")
# for i, row in enumerate(marks_static):
#     print(f"{i}: {row}")
# #====================== 02/05/25 ====================================================
# # Dynamic 2D Array
# marks_dynamic = []
# n=int(input("Enter n value "))
# for i in range(n):
#     print(f"\nEnter marks for {dynamic_names[i]} in 3 subjects:")
#     subjects = []
#     for j in range(3):
#         mark = int(input(f"Subject {j+1}: "))
#         subjects.append(mark)
#     marks_dynamic.append(subjects)

# print("Dynamic Marks (3 subjects):")
# for i, row in enumerate(marks_dynamic):
#     print(f"{dynamic_names[i]}: {row}")

# # Functions on 2D list
# def average(marks):
#     return round(sum(marks)/len(marks), 2)

# for i in range(n):
#     print(f"Average marks for {dynamic_names[i]}:", average(marks_dynamic[i]))



# print("\n========== String Operations ==========")


# name=input("Enter your string")
# print(f"this is my string {name}")

# my_string = "wel come to devix learning"
# print("Greeting:", my_string)

# Dynamic String (user input)
# custom_message = input("Enter your custom message: ")

# String functions
# print("Uppercase:", my_string.upper())
# print("Lowercase:", my_string.lower())
# print("Words in greeting:", my_string.split())
# print("Replace 'Devix' with 'Ramgopal':", my_string.replace("Devix", "Ramgopal"))
# print("Combined Message:", my_string + " - " + custom_message)

# # Using formatted string (f-string)
# for i in range(n):
#     print(f"\nReport Card for {dynamic_names[i]}")
#     print(f"Marks: {marks_dynamic[i]}")
#     print(f"Average: {average(marks_dynamic[i])}")
#     print(f"Status: {'Pass' if average(marks_dynamic[i]) >= 40 else 'Fail'}")

# # ----- Summary -----
# print("\n========== Summary ==========")
# print("Total students in system:", len(student_names + dynamic_names))
# print("Sample greeting string:", greeting)
# print("2D array of marks for dynamic students:", marks_dynamic)





# num1=int(input("Enter number one"))
# num2=int(input("Enter number Two"))
# print(f"sum is : {num1+num2}")



# ============= jumping statments 17/05/2025 ==============
# jumping statment are the process of controling flow of a program and transfer one part of a program into another part
# break , continue , pass , , return  
# break and continue are used in only loops 
# return and pass are use in function only
# print("This is break code example ==================")

# for i in range(1,11):
#     if(i==6):
#         print("Break here !", i)
#         break

#     print("This is i value ",i)
    
    
# print("This is continue code example ==================")

# for i in range(1,11):
#     if(i==6):
#         print("switch here !", i)
#         continue

#     print("This is i value ",i)

# print("This is return code example ==================")

# def ram():
#     print("This is function , before return keyword ")
#     return
#     print("This is function , after return keyword")


# ram()


#Args and kargs   

# def total_price(*ram):
#     total=0
#     for i in ram:
#         total+=i
#     return total   


# result=total_price(10,10,20,23,45,67) 
# result1=total_price(10,10.20,23) 
# result2=total_price(10,10.20,23,45,67,45,23) 

# print(f"Result is  {result}  \nSecond result is {result1} \nthird result is {result2}")
         
# def prepare_order(order_num, *items):
#     print(f"Preparing order \n #{order_num}")
#     for i in items:
#         print(f" {i}")
        
# prepare_order(101,"Burger","Fries","coke","ice-cream")   
# prepare_order(102,"Burger","Fries","coke","ice-cream","pizza","biryani")        
     

#========================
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
  
# user1=create_user_profile(name=["ram","gopal"],age=25,occupation="engineer")

# user2=create_user_profile(name="ramgopal",age=25,occupation="Designer")  
  
# user3=create_user_profile(name="gopal",age=25,occupation="developer" , gender="male")  
 
# print(user1)  
# print()
# print(user2) 
# print() 
# print(user3)  
# def congigure_product(**spaces):
#     print("Product congigurations :")
#     for spec, value in spaces.items():
#         print(f"{spec} : {value}")
        
# print(congigure_product(color="red", storage="256GB", warranty="2 year",waterproof=True,name="ram") )

  
  
  
  
  
# combine for both 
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
#         print(f"{key} : {value}")F
        
# electronic_shop("samyak electronics shop","Ram","gopal",laptop=["HP","DELL","MACBOOK","ASUS"], pirce="40000", warrenty="2 year",size="14 Inch")        


# def event_organizer(event_name, *volentir , **organize_types):
#     print(f"===== welcome to {event_name}")
#     print(f"Here my dedicated volentir {volentir}")
#     for key , value in organize_types.items():
#         print(f"{key} :{value}")  


# event_organizer("Tech-Event","Ram","gopal","syam",front_sheat="PM Sir",dinner=["one type","two type","three type"])  



#lamda functions--- lamda functions is also called as a anonymous function are small one line functions that are defined without name .

#   Normal function 
# def add(n):
#     print(n*10)
# add(10)    


# var=lambda n: n*10
# print(var(10))
# print(var(13))


# square= lambda x:x*x  
# print(square(10))

 

# quebe=lambda x: x*x*x 
# print(quebe(5))


# names=["Ramgopal", "Rohit","Gopal","Shyam"]

# lower_name=list(map(lambda name: name.lower(), names))
# print(lower_name)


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












# number=[1,2,3,4,5,6,7,8,9,10]
# odd_number=list(filter(lambda x:x%2!=0, number))
# print(odd_number)




# password=["abc123","Securep@ss","weak"]
# strong_pass=list(filter(lambda p: len(p)>8 and any(c.isupper() for c in p), password))

# print(strong_pass)



# import tkinter as tk 
# root=tk.Tk()

# buttons=[]
# for i in range(1,4):
#   def handler():
#     print(f"Button {i} clicked")
#   btn=tk.Button(root,text=f"Button {i}", command=handler)
#   btn.pack()
#   buttons.append(btn)
  
# for i in range(1,4):
#   btn.tk.Button(root,text=f"Button {i}", aommand=lambda num=i:print(f"Button {num}clicked"))
#   btn.pack()
#   root.mainloop()  






# nn=20
# nn1=30

# n=int(input("Enter n value "))
# n1=int(input("Enter n1  value "))
# # print("Hello system , This is first class 20+20")
# print("sum of",n ,"and",n1,"is :" ,n+n1)




#======================== class object =============================

# class student:
#   name="Om"
#   def __init__(self):
#     pass
  
#   def __init__(self,marks,clas,name):
#     self.marks=marks 
#     self.clas=clas
#     print("Object is created with marks and class")
#     print("My name is ",name)
#     print("My marks is ", marks)
#     print("My class is ", clas)
    
    
    
# s=student(23,"1st year","gopal")  
# s1=student(24,"2st year","ram")    
  
 
    
   




# class student:
#   name="ramgopal"
#   def __init__(self):
#     print(self)
#     print("Object is created ......")
    
#   def ram(self,name):
#     print("My name is ",name)
    
    
# s1=student()
# print(s1)      
# s1.ram("ram")





# class student:
#   name="ramgopal"
#   def __init__(self,fullname):
#     print(self)
#     print("Object is created ...... with name",fullname)
    
#   def ram(self,name):
#     print("My name is ",name)
    
    
# s1=student("Gopal")
# print(s1)      
# s1.ram("ram")

  

# ============== Inheritance ===================
# class animal:
#   def __init__(self,name,marks):
#     self.name=name
#     self.marks=marks
    
#   def eat(self):
#     print(f"{self.name} is eating food ....") 
#     print(f"{self.name} marks is {self.marks}") 
    
# class dog(animal):
#   def bark(self):
#     print("name is ", self.name)
#     print("Woof ...")    
    
    
# my_dog=dog("Buddy",56)
# my_dog.eat()
# my_dog.bark()
    
    
# class person1:
#   def method1(self):
#     print("This is method 1 for person 1 ....")  
# class pesron2:
#   def method2(self):
#     print("This is method 2 for person 2")
    
# class child(person1, pesron2):
#   def method3(self):
#     print("This is method 3 for child class .......")
    
# my_obj=child()

# my_obj.method1()
# my_obj.method2()
# my_obj.method3()    



# class devix:
#   c_name="DeviX solution"
#   c_owner="Ramgopal prajapati"
#   def c(self):
#     print("============== Wel-come to DeviX solution ==========")
  
# class indore:
#   i_branch="Vijay nagar indore MP" 
#   i_hr_name="Ram sir"
       
# class indore_hr(devix,indore):
#   def i_details(self):
#     self.c()
#     print("Coaching name is : ",self.c_name)
#     print("Coaching owneer is : ",self.c_owner)
#     print("Hr name is : ",self.i_hr_name)
#     print("Location is : ",self.i_branch)
        
        
# class delhi:
#   d_branch="Delhi MP" 
#   d_hr_name="Gopal sir"
          
# class delhi_hr(devix,delhi):
#   def d_details(self):
#     self.c()
#     print("Coaching name is : ",self.c_name)
#     print("Coaching owneer is : ",self.c_owner)
#     print("Hr name is : ",self.d_hr_name)
#     print("Location is : ",self.d_branch)
               
         
# obj=indore_hr()
# obj.i_details()
# print()
# obj1=delhi_hr()
# obj1.d_details()



# Static code 
# a=10
# a1=30
# print("sum of",a,"and",a1,"is",a+a1)
# print(f"sun of {a} and {a1} is {a+a1}")

# Dynamic code
# num=int(input("Enter one value"))
# num1=int(input("Enter two value"))
# print(f"Sum of {num} and {num1} is:- {num1+num}")







#================== file handling ===========  classes================

# create a file 

# f =open("ram.txt","x")
# print("File created successfully...........")

# Write data into files 
# f=open("file_name.txt","w")
# f.write("Hello this is my operations ....")
# f.write(" this is my operations  second....")
# print("Written data successfully .....")


# # read data into files 
# f=open("File_name.txt","r")
# # print(f.read(100))   #--Read size words
# # print(f.readline())  #-- Read single line 
# print(f.readlines()) #--Read entire line 

# # Append data into files
# f=open("File_name.txt","a")
# f.write("Add data here ......\n")
# print("Data append successfully....")


# Read and write 
# f=open("File_name.txt","r+")
# f.write("Add data here ......\n")

# print(f.readline())




# f=open("File_name.txt","w+")
# f.write("Add data here .....")
# print(f.readlines())





# ============  13/06/2025 ===== Execption handling in python ==========
# there are two types of error , 
# one is Synatx error -- compile time error
# second logical error-- run time error


# # Normal code 
# num=int(input("Enter table value"))
# print(f"Multiplication table of {num} is :-")
# for i in range(1,11):
#   print(f"{num} X {i} = {num*i}")

# print("This a imp line")  
  
  
# num=input("Enter table value")
# num="ee"
# print(f"Multiplication table of {num} is :-")

# try:
#  for i in range(1,11):
#      print(f"{int(num)} X {i} = {int(num*i)}") 
      
# except Exception as e:
#   print(e) 
#   print("Some error occur")
   
# print("Some important work here")
# print("Program End...........")  



# num=input("Enter table value")
# num="e"
# print(f"Multiplication table of {num} is :-")

# try:
#  for i in range(1,11):
#      print(f"{int(num)} X {i} = {num*i}")  
     
# except Exception as e:
#   print("Sorry some error occur") 
   
# print() 
# print("Some important work here")
# print("Program End...........")  


# num=input("Enter table value")
# num=8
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






#======== Random function in python  13/06/2025 =========

# Random function give values on the bases of unknown values
# Random - random values
# Randint(5, 10)- random value between 5-10
# choice (list name)- random value inside list etc.

# import random as r 

# print(r.random())

# print(r.randint(10,20))

# l =["ram", "gopal", "syam"]
# print(r.choice(l))


# print(r.randrange(100,1000))


# print("==== welcome to OTP Generate system====")
# print(F"Your OTP is :- {r.randint(1000,9999)}")






# Math Module in python ------ 14/06/2025 =================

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
# print()

# # Fabs of a number 
# print("This is Fabs function example ")
# print(f"This is Fabs values {m.fabs(-10.67)}")
# print(f"This is Fabs values {m.fabs(-10.67)}")
# print(f"This is Fabs values {m.fabs(80.67)}")
# print(f"This is Fabs values {m.fabs(0.67)}")
# print()
# print()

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



# ============================== 19/06/2025  ================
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
    
# # def add(a,b):
# #     print("Sum is :-",a+b)
# ram()   
# print()
# # add(1,2)
# print()  
# ram()   


# 
        
   
   
   


# Recursion is the process to call function itself , until specific condition meet
# def fact(n):
#   if n==0:
#     return 1
#   else:
#    return n*fact(n-1)


# n=int(input("Enter number"))
# print(fact(n))

# def fabo(n):
#   if n==0:
#     return 0
#   elif n==1:
#     return 1
#   else:
#     return fabo(n-1)+fabo(n-2)
  
  
# print(fabo(10))  

         













