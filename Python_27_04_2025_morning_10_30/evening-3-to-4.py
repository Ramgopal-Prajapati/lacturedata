#=====================01/05/2025====================================
#   Normal explanation about language and programming language 
# basic programs and working of a program


# ====================02/05/2025==================================
# variables



# num=20    # integer
# num1='a'   #character
# num2="ram" #string
# num3=29.676 # float
# num4=True # boolean
# print("This is integer type variables :",num)
# print("This is character type variables :",num1)
# print("This is string type variables :",num2)
# print("This is float type variables :",num3)
# print("This is boolean type variables :",num4)




# num=10
# num2=10
# print("This is id ", id(num))
# print("This is id ", id(num2))

# Develop a basic calculator program for dynamic two number 
# num1=int(input("Enter first number"))
# num2=int(input("Enter second number"))
# print("========== operators here ================")
# print(f"Addition of {num1} and {num2} is : {num1+num2}")
# print("Addition of",num1,"and", num2,"is", num1+num2)
# print(f"Subtraction of {num1} and {num2} is : {num1-num2}")
# print(f"Division of {num1} and {num2} is : {num1/num2}")
# print(f"Multiplication of {num1} and {num2} is : {num1*num2}")
# print(f"Modules of {num1} and {num2} is : {num1%num2}")


# write a python program to take user details in 7 line and display in terminal





#================= 03/05/21  operators ================================================
# Operator are the special symbol , that is used to perfom logic of operation on the variables and data values 
# Airthmatic operators
# # Arithmetic operators examples
# num1=50
# num2=40
# print("======= Arithmetic operator example====== ")
# # print("Addition of",num1,"and ",num2,"is ",num1+num2)
# print(f"Addition of {num1} and {num2} is : {num1+num2}")
# print(f"Subtraction of {num1} and {num2} is : {num1-num2}")
# print(f"Division of {num1} and {num2} is : {num1/num2}")
# print(f"Multiplication of {num1} and {num2} is : {num1*num2}")
# print(f"Modules of {num1} and {num2} is : {num1%num2}")



#Relational operator  == , != , > , < , >=, <=
# num1=10
# num2=20
# print("==========Relational operator example===")
# print(f"This is == operator : {num1==num2}")
# print(f"This is != operator : {num1!=num2}")
# print(f"This is > operator : {num1>num2}")
# print(f"This is < operator : {num1<num2}")
# print(f"This is >= operator : {num1>=num2}")
# print(f"This is <= operator : {num1<=num2}")



# num1=10  # and , or , not
# num2=10


# print("========== Logical operator example")
# print(f"This is logical and  operator : {(num1==num2 ) and (num1>=num2)}")
# print(f"This is logical or operator : {(num1>num2 )or (num1<num2)}")
# print(f"This is logical not operator : {not(num1>num2)}")



# Assignment operator 
# like=1
# print("this is like value :",like)
# like+=1
# print("this is like value :",like)
# like-=1
# print("this is like value :",like)
# like/=1
# print("this is like value :",like)
# like*=1
# print("this is like value :",like)




# all data tpye examples 




# f"This is /= operator {a}")
# a+10
# a=a+10
# a+=10


# # Identity operator
# a=10
# b=10
# print(f" Id of A is: {id(a)}")
# print(f" Id of B is: {id(b)}")



#Arithmetic operator
# +,-,/,*,%

# Comparison (Relational operator)
# ==,!= ,>,<,>=,<=

#Logical operator
# and , or , not

#Assignment operator
# a+=1 , a-=1,a/=1,a*=1,a%=2

#Identity operator
# 

# memberships operator
#


#============= 05/05/2025 ===================================================
#operators explain with code and  real life example




#===  07/05/2025==== Decision making statements========================
# it is block of code that is used to perform operation on the data values and take Decision according to conditions of a operators 
# There are four types of decision making statement 
# if , else 
# if , elif , else
# if elif , else , sub-conditions 
# switch case alternative 



# if , else--- case examples   --- single condition and single block of code 

# age =int(input("Enter your age"))
# print()
# print("======welcome to voting system ========")
# print()
# if (age>18): 
#     print("You can vote !")
#     print("This is good")
    
# else:
#     print(f" {age} is not valid to vote , try Again ")  
    
# print("Thank you to use Voting system======")     



# if , elif , else --- case example    -- multiple condition and multiple block of code 
# marks=int(input("Enter Marks "))
# print()
# print("Welcome to Samyak computer classes !")
# print()
# if marks>1 and marks<35:
#     print("You are fail !, try again")
# elif marks>36 and marks<=50:
#     print("You got C grade , need to improve")  
# elif marks>51 and marks<70:
#     print("You got B grade , need to improve")  
# elif marks>71 and marks<85:
#     print("You got A grade  ")
# elif marks>86 and marks<=100:
#     print("You got A+ grade ,Very Good  ")
# else:
#     print("Wrong marks value")    






#if , elif , else , multiple condition and multiple block of code  with  Nested -case example 

# age=int(input("Enter age ! "))
# print("=== welcome to male Voting system")  
# if age>18 and age<=100:
#     gender=input("Enter your gender")
#     if gender=="male":
#         print("You can vote")
#     else:
#         print("Sorry This is a only Male voting system")   
# elif  age>1 and age<17:
#     print("You can't vote , Age is less")   
# else:
#     print("You can't vote , Because invalid age ")  




# pin=int(input("Enter Your pin number"))

# if(pin==5678):
#     print("You can Access your account")

# else:
#     print("Wrong pin number")                                  



#============================= 09/05/2025 =========================================
# Switch case alternative , examples 

# choice =int(input("Enter your choice \n 1 for Tea \n 2 for coffee \n 3 for Juice \n 4 for exit\n"))
# print("==== Welcome to my cafe =======")
# if choice==1:
#     print("You Select Tea")
# if choice==2:
#     print("You Select Coffee")
# if choice==3:
#     print("You Select Juice")
# else:
#     print("You are Exit ! , Thanks to visiting with us !!!!")
            




# Write a python project for , Display Student report card with 12th stantared , including 5 subject marks , students details name class roll , all subject marks and average mark , assign grade with marks below 35 fail , 36-50 b grade etc , and display all necessary details of a students 



# name=input("Enter your name ")
# roll=input("Enter your roll number ")
# classs=input("Enter your class")
# hindi=int(input("Enter your hindi marks"))
# english=int(input("Enter your english marks"))
# social=int(input("Enter your social marks"))
# python=int(input("Enter your python marks"))
# sql=int(input("Enter your sql marks"))
# av=(hindi+english+social+python+sql)/5
# print()
# print("=========== Welcome to student report card system=================")
# print()
# print(f"Student name is === {name}")
# print(f"Student class is === {classs}")
# print(f"Student roll is === {roll}")
# print(f"You got a {hindi} in hindi")
# print(f"You got a {english} in English")
# print(f"You got a {social} in Social")
# print(f"You got a {python} in Python")
# print(f"You got a {sql} in SQL")
# print(f"You got {av}%")

# if av<35:
#     print("You are fail ! , try next year")
    
# elif av>36 and av<50:
#     print("You got a C Grade !")    
# elif av>50 and av<70:
#     print("You got a B Grade !")    
# elif av>70 and av<100:
#     print("You got a A Grade !, Very good")    

# else:
#     print("Invalid Marks !")


# print("======== Welcome to samyak computer classes=======\n")
# name=input("Enter Your name ")
# print(f"Hey {name} , welcome to our courses panel \n")
# ch=int(input("Enter 1 for Java\nEnter 2 for python\nEnter 3 for Data science"))
# if(ch==1):
#   print("You select Java\n10000 is your fees")
# elif(ch==2):
# elif(ch==3):
# else:
  
  
#========================== 10/05/2025 ===========================================?

#========= Function ====================
# functions in python ---- It is a block of code , that is use to reusability of code and make program efficient , suppose we have same task to perform , multiple time with different values , so we are going with function. Function define one time and use multiple time .we use "def" keyword to define function in python

# Types of function 
# --- with parameter with return type
# --- without parameter without return type
# --- with parameter without return type
# --- without parameter with return type

# def ram():
#     print("This is without parameter without return type")
# def ram1(n):
#     print("This is with parameter without return type ") 
#     print("This is ",n)
# def ram2():
#     print("This is without parameter with return type")  
#     return 
#     print("hell")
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

    
    
    
    
# =============== 12/05/2025 ==================================
# what are the data types and variables  explain with dynamic values examples   
# what is functions and its catagories  with code
# Decision making statements with code
#  write any three operator example with code 
# Print student report card for exam result 
    
   
    
# ============== for loop 15/05/2025 ================
#explations    



# for i in range(1,11):
#   print("hello samyak",i)
#   print("Hello")
  
# n=int(input("Enter table value"))
# for i in range(1,11):
#     print(f"Table of {n} * {i} is {n*i}")
    


# password =1234
# pin=0
# print("==== Welcome to my ATM Machine ==========")
# while(password != pin):
#     pin=int(input("Enter Your Pin Number"))
#     if(pin !=1234):
#         print(f"{pin} not correct , try again !")
#     else:
#         print(f"{pin} correct !")
#         print("Access granted !")
        
# print("Thanks to visiting")        
    
    

# n =int(input("Enter number , to check prime or not !"))
# count=0
# for i in range(1,n+1):
#     if(n%i==0):
#         count+=1        
        
# if(count==2):
#      print("Number is prime ")    
# else:
#     print("number not prime ")



# =========================function ==== 16/05/2025

# def check_number_prime_or_not(n):
#     count=0
#     for i in range(1,n+1):
#         if(n%i==0):
#             count+=1
#     if(count==2):
#         print(f"{n} is prime number")        
#     else:
#         print(f"{n} not a prime number")


# check_number_prime_or_not(10)        
       
        

#=================== while loop   17/05/2025 =========================

# password=1234
# attempt=0
# name=input("Enter your name to verify user !")
# print("============Welcome to ATM Machine ===============")
# print(f" Hey {name} , Most welcome to my ATM machine")

# while (attempt != password):
#     attempt=int(input("Enter ATM pin"))
#     if (attempt !=1234):
#         print(f"{attempt} Wrong pin . try again")
#     else:
#       print(f"{attempt} right pin .")
#       print("Success granded ....")    
    
# print("Thanks to visiting with us")        



#====================== 20/05/2025  jumping stataments =========
# jumping statement are the control the flow of a program or transefer one part to other part of a program
# Return -- it is used in function
# Break --It is used in loops
# Continue -- it is used in loops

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



# ================ list ,   , set , dictonary 21/05/2025 ===============

# a[0]="oo"  a.append("oo") a.insert(1,"oo")a.remove("oo") n=a.pop()



# list is the data type in python , it is changeable (mutable ) or store data in order form 
# orders means , store in indexing form (0,1,2....) , it use [] to store element
# print("======= This is List example =========")

# my_list=[10,2,300,4,5,6,7,8,4]

# my_list1=["ram",34,"gopal",34.43,True]

# print(my_list)
# print()
# print(f"{my_list[0] } is first element of list")
# print(f"{my_list[1] } is second element of list")
# print(f"{my_list[2] } is third element of list")
# print(f"{my_list[3] } is fourth element of list")
# print(f"{my_list[4] } is fifth element of list")
# print()



# for i in my_list:
#     print(i)

# my_list1=["ram","gopal","ji","om","okey"]
# print(my_list1[-1])    #last element
# print(my_list1[2:4])   #two -- four element (sub-list)
# print("without update",my_list1)    # without update
# print(f"{my_list1[0] } is first element of list")
# print(f"{my_list1[1] } is second element of list")

# my_list1[1]="gopal prajapati"   # update in index 
# my_list1.append("om")           # add in last 
# my_list1.insert(2,"rohit")     # add in index
# my_list1.pop()                # remove from last
# my_list1.remove("ji")         # remove from index

# for i in my_list1:
#     print(i)
    
# print("with update",my_list1)    # with update
    
    


#========================== 23/05/2025 ==============================
# # An ordered , immutable(Unchangeable) sequence of items , it is use () to store elements
# print("============ Tuple example ============")
# color=("red", "green", "blue","red","red")
# number=(1,2,3,4,5)   
# name=("ram", "gopal")
# print(color[0])
# print(color)
# for i in color:
#     print(i)  
# print("===== Operations on tuple ==========")
# com=color+name 
# print(com) 
# index=color.index("red")
# print(index)
# s=com[1:4]
# print(s)
# count=color.count("red")
# print(count)
# repeated=color*3
# print(repeated)
    

    

#======== dictionary
# A collection of key and value pairs , dictionaries are defined using curly braces {} to store elements 


# student={
#     "first_name":"Ram",
#     "second_name":"gopal",
#     "course":["c++","python","java"],
#     "class":"1st year",
#     "roll":29
# }

# for key,value in student.items():  # using for loop 
#     print(f"{key} :: {value}")
# print()    
# print(student)

# print(student["first_name"]) #  accessing value using key
# # print(student)  # entire dic print
# student["first_name"]="gopal"  # update values
# print(student)
# student.clear()  # delete entire dic(empty ) 
# print(student)
# del student    # remove dic



# # #   arrange all element in unordered form) number set (contains unique element  
# my_set={1,3,4,5,6,7,5,4,3,2,1}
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







#====================== 24/05/2025     Test ==================
# what is decision making statements 
# what is list , tuple , set , dictionary 
# calculate sum of n natural number
# calculate sum of element of list 
#Jumping statements


#=============== explanations of programs 26/05/2025 ====================================

# ===================== 27/05/2025=======================
# n=int(input("Enter number"))
# count=0

# for i in range(1,n+1):
#     if(n%i==0):
#         count+=1
        
# if(count==2):
#     print(f"{n} is prime number")      
# else:
#     print(f"{n} is not a prime number")      



# name=input("Enter your name")
# roll=int(input("Enter your roll number"))
# address=input("Enter your address")
# hindi=int(input("Enter Hindi marks"))
# english=int(input("Enter English marks"))
# science=int(input("Enter Science marks"))
# social=int(input("Enter Social marks"))


# print(f"Name of student is {name}")
# print(f"Roll number is {roll}")
# print(f"Hindi marks is {hindi}")
# print(f"english marks is {english}")
# print(f"science marks is {science}")
# print(f"social marks is {social}")
# print(f"Student got{(hindi+english+science+StopAsyncIteration)/5} %")








 
#============= 28/05/2025   modules and library =================================
# it is a fundamental concept  of python , that allow user to , use some part of a single program file into another files , to establish communication betweens files.



#============== 29/05/2025 *Args and **kwargs   =================

   
# Args and kargs

# def total_price(num,*ram):

#     total=0
#     print("Normal variable value is : ",num)
#     for i in ram:
#         total+=i
#     return total   

# result=total_price("ram",10,20,23,45,67) 

# result1=total_price("gopal",10) 

# result2=total_price("om",10,20,23,45,67,45,23,10,23,45,34,23,56) 

# print(f"Result is  {result}  \nSecond result is {result1} \nThird result is {result2}")
         

# #================================

# def prepare_order(order_num, *items):
#     print(f"Preparing order \n#{order_num}")
#     for i in items:
#         print(f" {i}")
        
# prepare_order(101,"Burger","Fries","coke","ice-cream")   
# prepare_order(102,"Burger","Fries","coke","ice-cream","pizza","biryani")        
     

# ========================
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

  
#================== 30/05/2025 Lambda function explanation =============


#========31/05/2025 ======== Lambda function code ======================================

#lamda functions--- lamda functions is also called as a anonymous function are small one line functions that are defined without name .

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





# =========== 31/05/2025 ===== Arrays ================


# =============== 02/06/2025===================
# print("========== One-Dimensional Array ==========")
# Array is a data type which store same type of data in a contigious memory location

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
#     name = input(f"Enter name of student {i+1}: ")
#     dynamic_names.append(name)
# print("Dynamic Student Names:", dynamic_names)

# dynamic_set ={1}

# n = int(input("Enter number of students you want to add: "))

# for i in range(n):
#     name = input(f"Enter name of student {i+1}: ")
#     dynamic_names.aad(name)
# print("Dynamic  set Student Names:", dynamic-set)

# # Common functions on 1D list
# print("Total Students:", len(student_names + dynamic_names))
# print("First Student:", student_names[0])
# print("Sorted Names:", sorted(student_names + dynamic_names))
# print("Is 'Ram' in list?",   "Ram" in student_names)



# print("\n========== Two-Dimensional Array ==========")
#Static 2D Array
# marks_static = [       
#     [85, 90, 95],  
#     [80, 70, 75],  
#     [88, 77, 66] ]          
# # print(marks_static)
# print("Static Marks (3 subjects):")

# for i, row in enumerate(marks_static):
#     print(f"{i}: {row}")
    
# print(marks_static[0][2])    
    
# #====================== 03/06/2025 =  ==================================================
# # Dynamic 2D Array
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

# # # #
# print("Dynamic Marks (3 subjects):")
# for i in marks_dynamic:
#     print(f"{i}")

# # Functions on 2D list
# def average(marks):
#     return round(sum(marks)/len(marks), 2)

# for i in range(n#     print(f"Average marks for {marks_dynamic[i]}:", average(marks_dynamic[i]))



#================== file handling =========== 04/06/2025================
# # create a file 
# ram =open("ramgopal.txt","x")
# print("File created successfully...........")
# # -----------------
# f=open("File_name.txt","w")
# f.write("Hello this is my operations with write only....\n")
# f.write("Second this is my operations with write only....\n")
# f.write("third this is my operations with write only....\n")
# print("Data written successfully.....")
# #-----------------

# # #read data into files 
# f=open("File_name.txt","r") 
# # print(f.read(100))   #--Read size words
# # print(f.readline())  #-- Read single line 
# print(f.readlines()) #--Read entire lines 
# # #-----------------

#Append data into files
# f=open("File_name.txt","a")
# f.write("new ramgopal ......\n")

# print("Data append successfully....")

# #-----------------

# # Read and write 
# f=open("File_name.txt","r+")
# f.write("Add data here ......\n")
# print(f.readline())
# #-----------------

# f=open("File_name.txt","w+")
# f.write("Add data here .....")
# print(f.readlines())
# print("data written .....")




# Constructor and destructor

# class ram:
  
#   def ik(self,name):
#     print("This is function ", name)
#     print()
    
#   def __init__(self):
#     print("Object is created...") 
#     print()
     
    
#   def __del__(self):
#     print("Object is destroyed ..")   
    

# obj=ram() 
# obj1=ram()  
 
# obj.ik("ram")
# obj1.ik("gopal")  
  





# ===== Object Oriented Programming language ======== 05/06/2025 ========


# class teacher:
#   organization="Samyak"
#   location="Indore "
#   def python(self,name,subject):
#     print("Company name is :-",self.organization)
#     print("Location is :-", self.location)
#     print("My name is :-", name)
#     print("My subject is :-",subject)
#   def sql(self,name , subject):  
#     print("Company name is :-",self.organization)
#     print("Location is :-",self. location)
#     print("My name is :-", name)
#     print("My subject is :-",subject)
    
# obj=teacher()    
# print(obj)    
# obj.python("ram sir","Python")
# print()
# obj.sql("Gopal sir","SQL")    



   
# class ram:
#   name="ramgopal"
#   def __init__(self,myname):
#     print()
#     print("constructor created for  !.......... ")
#     print("Object is created ")
#     print(myname)
#     print()
#   # def ramm(self,roll):
#   #   print("This is function",roll)  
  
  
#   def __del__(self):
#     print()
#     print("Object is destroyed ...")
#     print()
    
  
  
# obj = ram("ramgoapl")
# obj1=ram("gopal")
# obj2=ram(58)
# # obj.ramm(23)
     
   
   
   


# class teacher:
#   college_name="samyak college"
#   location="Indore"
  
#   def python(self):
#     print("This is python teacher")
#     print("college name is :",self.college_name)
#     print("college location is ",self.location)
    
#   def sql(self):
#     print("This is a sql teacher")
#     print("college name is :",self.college_name)
#     print("college location is ",self.location)

# t1=teacher()  
# t2=teacher()
# t3=teacher()

# # print(t1)
# # print(t2)
# # print(t3)
# t1.python()
# print()
# t2.sql()






#============= Inheritance  ==== 06/06/2025 ====================
# class samyak:
#   owner="Deepak sir"
#   company="Samyak classes"
#   Country="India"
#   def ok(self):
#     print("==== WELCOME TO MY COMPANY ====")
  
# class indore:
#   i_location="Vijay nagar indore "
#   i_hr_name="Pooja maam"  
  
# class delhi:
#   d_location="New Delhi"
#   d_hr_name="Ayushi maam"  
  
# class branch1(samyak,indore):
#   def details_of_indore(self):
#     self.ok()
#     print("Company name is :- ",self.company)
#     print("Company owner is :-", self.owner)
#     print("Company country is :- ", self.Country)
#     print("Indore location is :-", self.i_location)
#     print("Indore hr name is :-", self.i_hr_name)
    
# class branch2(samyak,delhi):
#   def details_of_delhi(self):
#     self.ok()
#     print("Company name is :- ",self.company)
#     print("Company owner is :-", self.owner)
#     print("Company country is :- ", self.Country)
#     print("Delhi location is :-", self.d_location)
#     print("Delhi hr name is :-", self.d_hr_name)
    
  
# hr1=branch1()
# hr2=branch2()


# hr1.details_of_indore()
# print()
# hr2.details_of_delhi()
    
    
#===================== 09/06/2025 ============= Constructor ==========================
# constructor is the concept of object oriented programming language ,
# that created when object is initialization and destroyed when object is relies memory ...

# class student:
#   def __init__(self):
#     print("constructor created for  !.......... ")
    
#   def __del__(self)  :
#     print("Object destroy , memory relies ")
  
  
# ram=student()
# print()
# ram1=student()
# print()
# ram2=student()
# print()
# ram3=student()
# print()






#================== 10/06/2025 ========================================
# class student:
#   company="Samyak Computer classes"
#   owner ="Deepak sie"
#   country="India"
#   def __init__(self,hr,hr_id,location):
#     print("constructor created for  !.......... ")
#     print("Company name is :", self.company)
#     print("Company located in : ", self.country)
#     print("Owner of company is ", self.owner)
#     print("Hr name is ", hr)
#     print("Location is ",location)
#     print("HR Id is ",hr_id)
#   def __del__(self)  :
#     print("Object destroy , memory relies ")
  
  
# ram=student("Ram sir","IT30","Vijay nagaer indore")
# print()
# ram1=student("Gopal sir","IT31","Bhopal")
# print()
# ram2=student("Delhi","IT32","New delhi")



#========= 11/06/2025 ==================================
  
# write a python code for , use a constructor and destructor  and function in a single class and perform object creation on this class .

# class student:
#   company="Samyak Computer classes"
#   owner ="Deepak sie"
#   country="India"
#   def __init__(self,hr,hr_id,location):
#     print("constructor created for  !.......... ")
#     print("Company name is :", self.company)
#     print("Company located in : ", self.country)
#     print("Owner of company is ", self.owner)
#     print("Hr name is ", hr)
#     print("Location is ",location)
#     print("HR Id is ",hr_id)
#   def ram():
#     print("Hello this is function")

#   def __del__(self)  :
#     print("Object destroy , memory relies ")
# ram=student("Ram sir","IT30","Vijay nagaer indore")
# print()
# ram1=student("Gopal sir","IT31","Bhopal")
# print()
# ram2=student("Delhi","IT32","New delhi")
# ram2.ram()



# write a python code for ,concept of Car shop - have different different car models and have features of each models , so , write a code for understands the car models concept using class object 

# write a python code for , Indian government with 5+ states and there populations understanding with villages using class object

# Write a python code for contains decision making statements and Array inside the class and object concept



# ===============     12/06/2025 -- 17/06/2025   ===class-off-by-student==============




# =============== 18/06/2025     Execption handling in python ==========


# Normal code 

# num="rm"
# print(f"Multiplication table of {num} is :-")

# for i in range(1,11):
#   print(f"{num} X {i} = {int(num)*i}")
  
# print("MY IMP Work here")  
  
  
  
# num=input("Enter table value")

# print(f"Multiplication table of {num} is :-")

# try:
#  for i in range(1,11):
#      print(f"{int(num)} X {i} = {int(num)*i}")
       
# except Exception as r:
#   print(r)  
#   print("Error for mistake")
  
# print("Some important work here")
# print("Program End...........")  



# num=input("Enter table value")

# print(f"Multiplication table of {num} is :-")

# try:
#  for i in range(1,11):
#      print(f"{int(num)} X {i} = {num*i}")  
     
# except Exception as e:
#   print(e)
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
  
# print("Some imp work here .......")   






# ============= 19/06/2025 == Scope of a variable ======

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









#======== Random Modules in python  28/06/2025 =========
# Random function give values on the bases of unknown values
# Random - random values
# Randint(5, 10)- random value between 5-10
# choice (list name)- random value inside list etc.

# import random as r 
# print(r.random())

# print(r.randint(100,200))

# print(r.randrange(100,1000))

# l =["ram", "gopal", "syam","om","yashi","rohit"]
# print(r.choice(l))

# print("==== welcome to OTP Generate system====")
# print(F"Your OTP is :- {r.randint(1000,9999)}")




 #Math Module in python ------ 19/06/2025 =================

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




#============================== 20/06/2025  ================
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





#========== Slicing in python =========== 21/06/2025 ==========  
# It is a method to reverse  list , and string without creating external logic   

# How to reverse Array
# n=[1,2,3,4,5,6,7] 
# n1=n[::-1]
# print("Actual Array is : ",n)
# print()
# print("Reverse Array is : ",n1)
# print()
# #  How to Reverse String
# name="ramgopal"

# print("Actual Name  is : ",name)
# print()
# print("Reverse Name  is : ",name[::-1])

# # How to reverse Loop
# for i in range(10,1,-2):
#   print(i)







# Virtualization -----  Virtualization is the Process to build a same configration and features of software and hardware in out local system ,
#- mainly used for , create multiple operating system or high software and their application to freely used 



# pip , package installer for python -- It is pre-build method that provide way to install python modules .
# like Pandas, numpy etc
# pip install numpy , or pip i numpy .

# import numpy as np 
# print(np.array(1))
  
  
  
  
  
#==========   Threading in python ====  23/06/2025=====
# Threads in python , often referred to as multithreading , enable the execution of multiple independent sequences of instructions within single program  

# import threading  as a
# import time
# def task(name, delay):
#   print(f"Thread {name} starting .....")
#   time.sleep(delay)
#   print(f"Thread {name}  Finished ..")
#   time.sleep(10)
  
# thread1=a.Thread(target=task,args=("one",12))
# thread2=a.Thread(target=task,args=("Two",8))

# thread1.start()
# thread2.start()

# thread1.join()
# thread2.join()

# print("Main Thread , all thread finished ....")  



# import threading  as t
# import time
# def boil_water():
#   print("Boiling water for Tea.......")
#   time.sleep(10)
#   print("Water is boiled , Tea is ready ")
#   time.sleep(5)
  
# def Toast_bread():
#   print("Toasting bread.....")
#   time.sleep(5)
#   print("Bread toasted ...")
  
  
# tea_thread=t.Thread(target=boil_water)
# toast_thread=t.Thread(target=Toast_bread)
  
# tea_thread.start()
# toast_thread.start()
  
# tea_thread.join()
# toast_thread.join()

# print("Breakfast is ready........")  








  #---------------------To connect database----------
idd=int(input("Enter your id"))
name="gopal"
age=45
  
  
  
import sqlite3      # pip install sqlite3
con=sqlite3.connect("my_database.db")   # to create database 

cursor=con.cursor()

# to create query in sql , with python 
cursor.execute('''   
                 CREATE TABLE IF NOT EXISTS student(id INTEGER PRIMARY KEY,
                 name TEXT,
                 age INTEGER)
                 ''')

cursor.execute("INSERT INTO student(id , name , age) VALUES(?,?,?)",(idd,name,age))
con.commit()  # to save data 
con.close()  # to close data 
print("Successfully completed .....")





# # connect to my sql

# import mysql.connector   # pip install mysql-connector-python

# con=mysql.connector.connect(
#   host:"localhost",
#   user:"your_username",
#   password:"pass",
#   database:"your database"
# )
# cursor=con.cursor()
# cursor.execute("SELECT * FROM student")
# for i in cursor.fetchall():
#   print(i)

# con.close()








# Recursion is the process to call function itself , until specific condition meet

# def fact(n):
#   if n==0:
#     return 1
#   else:
#    return n*fact(n-1)

# print("Facrorial is ",fact(5))



# # without recursion 
# n=5
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
    
# print("Factorial is : ", fact)    
    


# def fabo(n):
#   if n==0:
#     return 0
#   elif n==1:
#     return 1
#   else:
#     return fabo(n-1)+fabo(n-2)
  
  
# print(fabo(10))  



# def reverse_string(s):
#     if len(s) == 0:
#         return ""
#     return s[-1] + reverse_string(s[:-1])

# print(reverse_string("hello"))  # Output: "olleh"
# print(reverse_string("gopal"))  # Output: "laoig"






# def sum_natural(n):
#     if n == 1:
#         return 1
#     return n + sum_natural(n - 1)

# print(sum_natural(5))  # Output: 15



#====================== Virtual Environment ======================

#---- create folder 
#---- open folder into vs-code (Code editor)
#---- Open terminal
#---- type "python -m venv folder_name" -(python -m venv ram)
#---- ctrl +shift+ p , and enter select python interprator
#---- select , create new environment  and find path
#---- select , folder_name -> scripts -> python.exe file 
#---- go to the folder_name and do your work ,,,,,,,,


