

num=input("Enter table value")

print(f"Multiplication table of {num} is :-")

try:
 for i in range(1,11):
     print(f"{int(num)} X {int(i)} = {int(num*i)}")  
     
except Exception as e:
  print(e)
  print("Sorry some error occur") 
   
print() 
print("Some important work here")
print("Program End...........")  
