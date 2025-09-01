#==========  Basic calculator =========
    # Operators
    # Variables
    # data types
    # Tokens 
    # Basic syntax
    
    
#==========  AGE CHECK , Grade assigning, Voting system , salary check =========
    # Operators
    # Variables
    # data types
    # Tokens 
    # Basic syntax 
    # decision making statements
    
#==========  ATM Machine and Advance calculator =========
    # Operators
    # Variables
    # data types
    # Tokens 
    # Basic syntax 
    # decision making 
    # loops
    
#==========  student report card , advance grading system , full ATM Machine  =========
    # Operators
    # Variables
    # data types
    # Tokens 
    # Basic syntax 
    # decision making statement         
    # loops
    # functions
    
    
#==========  Online caffee manu , counseling panal , courses listing system =========
    # Operators
    # Variables
    # data types
    # Tokens 
    # Basic syntax
    # decision making statement 
    # loops
    #function 
    # list tuple dic set
    # args and kwargs 
    
    
        
#========== ATM Machine system ========



# correct_pin="2345"
# balance=10000

# while(True):
#     pin=input("Enter Your pin number or exit for stop\n")
#     if(pin =="exit"):
#         print("Thank You for using ATM machine, GoodBye !\n")
#         break
        
#     if(pin==correct_pin):
#         print("PIN Verified successfully !\n")
        
#         while(True):
#             print("======== ATM Manu==========\n")
#             print("=== 1.Withdraw===")
#             print("=== 2. Check Balance ===")
#             print("=== 3. Deposit Amount===")
#             ch=int(input("Enter Your choice \n"))
            
#             if(ch==1):
#                 amount=int(input("Enter Amount you want to Withdraw !\n"))
#                 if amount<=balance:
#                      balance-+amount
#                      print("Amount withdraw successfully ")
#                 else:
#                     print("Insufficient Balance \n")    
#             elif(ch==2):
#                 print(f"Your current Balance is {balance}:\n")
#             elif(ch==3):
#                 amount=int(input("Enter Amount you want to deposit\n"))
#                 balance+=amount
#                 print("Deposit Amount successfully \n")
#             else:
#                 print("Invalid Option , Please try again\n")
                
#             cont=input("Do you want to continue (yes / no)\n")
#             if(cont.lower()!="yes"):
#                 print("Thank you for using ATM Machine , GoodBye \n")
#                 break
           
#     else:
#         print("Invalid Pin , Try again\n")                        
        
        
        
        
        
        

# correct_pin=2345
# balance=10000

# while(True):
#     pin=int(input("Enter Your pin number\n"))
#     # if(pin !=2345):
#     #     print("Thank You for using ATM machine, GoodBye !\n")
        
#     if(pin==correct_pin):
#         print("PIN Verified successfully !\n")
#         print("======== ATM Manu==========\n")
#         print("=== 1.Withdraw===")
#         print("=== 2. Check Balance ===")
#         print("=== 3. Deposit Amount===")
#         ch=int(input("Enter Your choice \n"))
            
#         if(ch==1):
#             amount=int(input("Enter Amount you want to Withdraw !\n"))
#             if amount<=balance:
#                 balance-+amount
#                 print("Amount withdraw successfully ")
#             else:
#                 print("Insufficient Balance \n")    
#         elif(ch==2):
#             print(f"Your current Balance is {balance}:\n")
#         elif(ch==3):
#             amount=int(input("Enter Amount you want to deposit\n"))
#             balance+=amount
#             print("Deposit Amount successfully \n")
#         else:
#             print("Invalid Option , Please try again\n")
                
         
#     else:
#         print("Invalid Pin , Try again\n") 
         
#     cont=input("Do you want to continue (yes / no)\n")
#     if(cont!="yes" or cont!="YES"):
#         print("Thank you for using ATM Machine , GoodBye \n")
#         break
    
    
    #========================================================================================
    
    
    
    
    
# password=1234
# pin=0

# while(password!=pin):
#     pin=int(input("Enter Your pin number .....\n"))
#     if(pin!=1234):
#         print(f"{pin} is wrong , try Again......")
#     else:
#         print(f"{pin} is right , Access Granted ...")    


# print("Thanks to visiting with Us ...................")   


#============================================================================================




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




#============================================================================================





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

    
    
    
#============================================================================================






# def electronic_shop(shop_name, *employee , **items_o):
#    print(f"Best Electronic shop name is :- {shop_name}")
#    print(f"Employees :{employee}")
#    print(f"Items list is :")
#    for key , value in items_o.items():
#         print(f"{key} : {value}")
        
# electronic_shop("samyak electronics shop","Ram","gopal",laptop=["HP","DELL","MACBOOK","ASUS"], pirce="40000", warrenty="2 year",size="14 Inch")  




#===========================================================================================


    
    
#  class samyak:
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
  
  
  
#===========================================================================================



# import threading 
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
  
  
# tea_thread=threading.Thread(target=boil_water)
# toast_thread=threading.Thread(target=Toast_bread)
  
# tea_thread.start()
# toast_thread.start()
  
# tea_thread.join()
# toast_thread.join()

# print("Breakfast is ready........") 




#====================== Interview simulation project Advance ================


# import threading
# import time
# import random
# from datetime import datetime, timedelta

# class Candidate:
#     def __init__(self, name, position):
#         self.name = name
#         self.position = position
#         self.hr_interview_passed = False
#         self.technical_interview_passed = False
#         self.selected = False

# class InterviewProcess:
#     def __init__(self):
#         self.candidates = []
#         self.interviewers = ["John (HR)", "Sarah (HR)", "Mike (Technical)", "Lisa (Technical)"]
#         self.positions = ["Software Engineer", "Data Analyst", "UX Designer", "Product Manager"]
    
#     def add_candidate(self, name, position):
#         candidate = Candidate(name, position)
#         self.candidates.append(candidate)
#         print(f"\n{name} has arrived for {position} position interview")
#         return candidate
    
#     def hr_interview(self, candidate):
#         print(f"\nHR interview starting for {candidate.name}")
#         time.sleep(random.uniform(2, 5))  # Simulate interview time
        
#         # Randomly decide if candidate passes HR round (80% chance)
#         candidate.hr_interview_passed = random.random() < 0.8
        
#         if candidate.hr_interview_passed:
#             print(f"{candidate.name} passed the HR interview!")
            
#             # Schedule technical interview in 2-3 days
#             interview_date = datetime.now() + timedelta(days=random.randint(2, 3))
#             print(f"Technical interview scheduled for {interview_date.strftime('%Y-%m-%d')}")
            
#             # Simulate waiting for technical interview
#             time.sleep(3)
#             self.technical_interview(candidate)
#         else:
#             print(f"{candidate.name} did not pass the HR interview")
#             print(f"{candidate.name} is not selected for the position")
    
#     def technical_interview(self, candidate):
#         print(f"\nTechnical interview starting for {candidate.name}")
#         time.sleep(random.uniform(3, 7))  # Simulate longer technical interview
        
#         # Randomly decide if candidate passes technical round (60% chance)
#         candidate.technical_interview_passed = random.random() < 0.6
        
#         if candidate.technical_interview_passed:
#             print(f"{candidate.name} passed the technical interview!")
            
#             # Final selection (50% chance of being selected even after passing)
#             candidate.selected = random.random() < 0.5
            
#             if candidate.selected:
#                 print(f"CONGRATULATIONS! {candidate.name} has been SELECTED for {candidate.position} position!")
#                 print("Offer letter will be sent via email within 3 working days.")
#             else:
#                 print(f"{candidate.name} performed well but we decided to move with another candidate.")
#         else:
#             print(f"{candidate.name} did not pass the technical interview")
#             print(f"{candidate.name} is not selected for the position")
    
#     def start_interview_process(self, candidate):
#         interviewer = random.choice([i for i in self.interviewers if "HR" in i])
#         print(f"\n{interviewer} is conducting HR interview with {candidate.name}")
#         self.hr_interview(candidate)
    
#     def simulate_day(self):
#         print("=" * 50)
#         print("INTERVIEW DAY SIMULATION")
#         print("=" * 50)
        
#         # Add some candidates
#         candidates_data = [
#             ("Alice Johnson", "Software Engineer"),
#             ("Bob Smith", "Data Analyst"),
#             ("Charlie Brown", "UX Designer"),
#             ("Diana Prince", "Product Manager"),
#             ("Edward Davis", "Software Engineer")
#         ]
        
#         threads = []
        
#         for name, position in candidates_data:
#             candidate = self.add_candidate(name, position)
            
#             # Create a thread for each candidate's interview process
#             thread = threading.Thread(target=self.start_interview_process, args=(candidate,))
#             threads.append(thread)
#             thread.start()
            
#             # Add a small delay between candidate arrivals
#             time.sleep(1)
        
#         # Wait for all threads to complete
#         for thread in threads:
#             thread.join()
        
#         # Display final results
#         self.display_results()
    
#     def display_results(self):
#         print("\n" + "=" * 50)
#         print("FINAL INTERVIEW RESULTS")
#         print("=" * 50)
        
#         selected = [c for c in self.candidates if c.selected]
#         passed_technical = [c for c in self.candidates if c.technical_interview_passed and not c.selected]
#         passed_hr = [c for c in self.candidates if c.hr_interview_passed and not c.technical_interview_passed]
#         rejected = [c for c in self.candidates if not c.hr_interview_passed]
        
#         print(f"\nSELECTED ({len(selected)}):")
#         for candidate in selected:
#             print(f"   - {candidate.name} for {candidate.position}")
        
#         print(f"\nPassed Technical but not selected ({len(passed_technical)}):")
#         for candidate in passed_technical:
#             print(f"   - {candidate.name} for {candidate.position}")
        
#         print(f"\nPassed HR only ({len(passed_hr)}):")
#         for candidate in passed_hr:
#             print(f"   - {candidate.name} for {candidate.position}")
        
#         print(f"\nRejected in HR round ({len(rejected)}):")
#         for candidate in rejected:
#             print(f"   - {candidate.name} for {candidate.position}")

# # Run the simulation
# if __name__ == "__main__":
#     interview_process = InterviewProcess()
#     interview_process.simulate_day()







#=================== without object oriented ========================



import time
import random
from datetime import datetime, timedelta

# Candidate information
candidate_names = ["Alice", "Bob", "Charlie", "Diana", "Edward", "Fiona"]
positions = ["Software Engineer", "Data Analyst", "UX Designer", "Product Manager"]

# Interview status tracking
candidates_status = {}

def hr_interview(candidate_name, position):
    """Simulate HR interview process"""
    print(f"\nHR interview starting for {candidate_name} ({position})")
    time.sleep(random.uniform(1, 3))  # Simulate interview time
    
    # Randomly decide if candidate passes HR round (80% chance)
    hr_passed = random.random() < 0.8
    
    if hr_passed:
        print(f"{candidate_name} passed the HR interview!")
        return True
    else:
        print(f"{candidate_name} did not pass the HR interview")
        return False

def technical_interview(candidate_name, position):
    """Simulate technical interview process"""
    print(f"\nTechnical interview starting for {candidate_name}")
    time.sleep(random.uniform(2, 4))  # Simulate technical interview
    
    # Randomly decide if candidate passes technical round (60% chance)
    tech_passed = random.random() < 0.6
    
    if tech_passed:
        print(f"{candidate_name} passed the technical interview!")
        return True
    else:
        print(f"{candidate_name} did not pass the technical interview")
        return False

def final_selection(candidate_name, position):
    """Make final selection decision"""
    time.sleep(5)  # Simulate deliberation time
    
    # Random selection (50% chance even after passing interviews)
    selected = random.random() < 0.5
    
    if selected:
        print(f"CONGRATULATIONS! {candidate_name} has been SELECTED for {position}!")
        print("Offer letter will be sent via email within 3 working days.")
    else:
        print(f"{candidate_name} performed well but we decided to move with another candidate.")
    
    return selected

def simulate_interview_process():
    """Main function to simulate the interview process"""
    print("=" * 50)
    print("INTERVIEW DAY SIMULATION")
    print("=" * 50)
    
    # Process each candidate
    for candidate_name in candidate_names:
        position = random.choice(positions)
        print(f"\n{candidate_name} has arrived for {position} position interview")
        
        # Store candidate status
        candidates_status[candidate_name] = {
            'position': position,
            'hr_passed': False,
            'tech_passed': False,
            'selected': False
        }
        
        # HR Interview
        hr_result = hr_interview(candidate_name, position)
        candidates_status[candidate_name]['hr_passed'] = hr_result
        
        if not hr_result:
            continue  # Skip to next candidate if failed HR
            
        # Schedule technical interview in 2-3 days
        interview_date = datetime.now() + timedelta(days=random.randint(2, 3))
        print(f"Technical interview scheduled for {interview_date.strftime('%Y-%m-%d')}")
        
        # Simulate waiting for technical interview
        print(f"{candidate_name} is waiting for technical interview...")
        time.sleep(7)  # Simulate waiting time
        
        # Technical Interview
        tech_result = technical_interview(candidate_name, position)
        candidates_status[candidate_name]['tech_passed'] = tech_result
        
        if not tech_result:
            continue  # Skip to next candidate if failed technical
            
        # Final selection
        final_result = final_selection(candidate_name, position)
        candidates_status[candidate_name]['selected'] = final_result
        
        # Small delay before next candidate
        time.sleep(5)
    
    # Display final results
    display_results()

def display_results():
    """Display final interview results"""
    print("\n" + "=" * 50)
    print("FINAL INTERVIEW RESULTS")
    print("=" * 50)
    
    selected_count = 0
    tech_passed_count = 0
    hr_passed_count = 0
    rejected_count = 0
    
    for candidate, status in candidates_status.items():
        if status['selected']:
            selected_count += 1
            print(f"{candidate} - SELECTED as {status['position']}")
        elif status['tech_passed']:
            tech_passed_count += 1
            print(f"{candidate} - Passed technical but not selected")
        elif status['hr_passed']:
            hr_passed_count += 1
            print(f"{candidate} - Passed HR only")
        else:
            rejected_count += 1
            print(f"{candidate} - Rejected in HR round")
    
    print("\n" + "=" * 50)
    print(f"Total Candidates: {len(candidate_names)}")
    print(f"Selected: {selected_count}")
    print(f"Passed Technical but not selected: {tech_passed_count}")
    print(f"Passed HR only: {hr_passed_count}")
    print(f"Rejected in HR round: {rejected_count}")

# Run the simulation
if __name__ == "__main__":
    simulate_interview_process()