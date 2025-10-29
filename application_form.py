Full_name = input("Enter your full name: ")
DOB = input("Enter your date of birth: ")
Gender = input("Indicate your gender(female or male): ")
Marital_status = input("Are you single or married? ")
state = input("Which state are you from? ")
nationality = input("Which country are you from? ")
Residential_Address = input("Enter your Residential address: ")
contact_info = input("Enter your phone number: ")
email_address = input("Enter your email address: ")
print("\n")
print("*" * 50)

print(f"Your name is {Full_name}")
print(f"You were born on {DOB}")
print(f"You are a {Gender}")
print(f"Your are {Marital_status}") 
print(f"You are from {state}")
print(f"You from {nationality}")
print(f"You are residing at {Residential_Address}")
print(f"Your phone number is {contact_info}")
print(f"Your email address is {email_address}") 
print("\n")
print("*" * 50)


 #Create a data pipeline setup using Input Function 
user_role = "Guest" #Initialize a variable User_role with the default value "Guest"
job_title = input("What is your job title? ") #Use input() to ask "What is your job title?"
user_role = job_title #Reassign User_role with the User's 

print(f"welcome {job_title} to our data platform!" ) 
