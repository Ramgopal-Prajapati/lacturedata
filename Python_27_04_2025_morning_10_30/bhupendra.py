
# ==================== 19/08/2025 ==============================

# Programming Language is the way to Communication between the system or person .


# print()---a function that is used to display output in terminal 

# num=104567845673456745
# print("Hello, I'M Ram sir ..., python ","this is new string ")
# print(num+45)

# print(10+10,"Hello, I'M Ram sir ..., python 10+10")

# num=100
# print("Hello, I'M Ram sir ..., python : n",num)




#================== Variables -- it is container or location which is used to store data values==========

# rules of variables 
     # we can't start variable name with number 
          # 1num not valid  , num1 valid 
     # we can't start variable name with special character except underscore
          # &num not valid , _num valid
     # Don't use Keyword as a variable name (int , float , class, def)
     # variable name should be proper 
     # there is no space between variable name ( my name not valid - myname / my_name valid )
    
# num1=1000 
# num2=3434.54
# num3=True
# num4="gopal"
# num5='c'
# print("=========  All data types examples ==========\n")       
# print("This is integer value : ",num1)
# print("This is float value : ",num2)
# print("This is boolean value : ",num3)
# print("This is string value : ",num4)
# print("This is character value : ",num5)



# num1=int(input("Enter integer type value "))
# num2=float(input("Enter float type value "))
# num3=input("Enter character type value ")
# num4=input("Enter string type value ")
# num5=bool(input("Enter boolean type value "))

# print("\n=========  All data types examples(Dynamic values ) ==========\n")       
# print("This is integer value : ",num1)
# print("This is float value : ",num2)
# print("This is boolean value : ",num3)
# print("This is string value : ",num4)
# print("This is character value : ",num5)


# input function is used to get value from user and store into the variables (in this case num1). input function take value default in string formate 


# num1=int(input("Enter first number "))
# num2=int(input("Enter second number "))

# print("sum of ",num1," and ",num2," is :",num1+num2)
# print(f"sum of {num1} and {num2} is  :{num1+num2}")

        



#================ Operators ===== 14/06/2025 =====================
# Operators are used to perform operations on variables and values , they can be classified into several types :
# 1. Arithmetic operators
# 2. Assignment operators
# 3. Comparison operators (relational operators)
# 4. Logical operators
# 6. Identity operators
# 7. Membership operators


# Arithmetic operators are used to perform mathematical operations like addition,subtraction,multiplication,division etc.
# num1=5
# num2=2

# print(f"======This is Arithmetic operator example=====\n")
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
# like +=10 # like = like +10
# print(f"value of like is : {like}")
# like -=1 # Like =like-1
# print(f"value of like is : {like}")
# like *=2 # like =like *2
# print(f"value of like is : {like}")
# like /=2 # like = like /2
# print(f"value of like is : {like}")



# Comparison operators are used to compare two values and return a boolean value (True or False ) based on the comparison.

# num1=10
# num2=20
# print(f"This is Comparison (Relational ) Operators example")
# print(f"Is {num1} equal to {num2} ? : {num1==num2}") 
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


# name="gopal"
# password=1234
# print("You can get access if true , not get access if  : ",name=="gopal" and password==1234)


# Membership operator 

# n=[1,2,3,4,5,6]
# print(5  in  n)  # 
# print(10 not in n ) #  


# # Id operator 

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
           






# print("======== Welcome to samyak computer classes=======\n")
# name=input("Enter Your name ")
# print(f"Hey {name} , welcome to our courses panel \n")
# ch=int(input("Enter 1 for Java\nEnter 2 for python\nEnter 3 for Data science"))
# if(ch==1):
#   print("You select Java\n10000 is your fees")
# elif(ch==2):
# elif(ch==3):
# else:
  

