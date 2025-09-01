# num = eval(input("Enter Number ")) 
# for i in range(1,11):
#     print("2 *",i,"=",num*i)



# def reversearea(s):
    # if len(s)<=1:    function to check string palindronm
    #     return True
    
    # if s[0]!=s[-1]:
    #     return False
    
    # return reversearea(s[1:-1])   
    
    


# print(reversearea("ram"))      
# s=input("enter string")
# def revers(s):
#     if len(s)<=1:     function to make string revers
#         print("String length is zero / one")
#     else:
#         print("The revers string is : ",s[-1::-1])    
        
        
        
# revers(s)        





# s="this is ramgopal prajapati hai "
# a=s.title() # make a all word first letter capital
# print(a)
# print("ramgopal" in s) # to check value present or not 
            
# l=["ram",48,98,34,"ok"]
# s="this is a ramgopal prajapati"
# ll=s.split()
# print(ll)



# import random
# otp=int(random.randint(20000,100000))
# print("This is your one time password",otp," ")

# import random
# l=["ram","rashi","sp"]
# friends=(random.choice(l))
# print("This is your friends",friends)

# a="this is ramgopal prajapati "
# s=a.capitalize()
# print(s)


# def fun(s):
#     if len(s)<=1:
#         print("String is small")
#     else:
#         print("Reverse String is :- ",s[::-1])    
        
# s=input("Enter string !")        
# ans=fun(s)
# print(ans)


# prime number check program
# def fun(num):
#     if num<=1:
#         return False
    
#     for i in range(2, int(num**0.55)+1):
#         if num%i==0:
#             return False
        
#     return True

# num=int(input("Enter number "))    
# if fun(num):
#     print(f"{num} is a prime number ")
    
# else:
#     print(f"{num} is not a prime number")    











# def fun(arr, e):
#     return e in arr


# arr=[1,2,3,4,5,6]
# e = int(input("Enter number you want to search"))
# if fun(arr,e):
#     print(f"{e} is found in array")
    
# else:
#     print(f"{e} is not found in array")    
    
    
    
    
    
    
    
# def fun(arr,e):
#     for i in arr:
#         if i==e:
#             return True
#         return False
    
    
# arr=[1,2,3,4,5]    
# e=int(input("Enter number "))
# if fun(arr,e):
#     print(f"{e} is found in array")
    
# else:
#     print(f"{e} is not found in array")    










# split string from the nth positions

# def fun(s,n):
#     return [s[i:i+n] for i in range(0,len(s),n)]


# input_s=input("Enter strinng")
# n=int(input("Enter position"))
# ans=fun(input_s,n)
# print(ans)



# Reverse array or list 
# def fun(a):
#     return a[::-1]

# a=[1,2,3,4,5]
# ans= fun(a)
# print(ans)



# def fun(a):
#     re=[]
#     for i in a:
#         re.insert(0,i)
        
#     return re
# a=[1,2,3,4,5,6,7]    
# ans =fun(a)
# print(ans)


