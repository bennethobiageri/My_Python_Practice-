# Create a Variable 
'''1. First name 
2. Middle name 
3. Last name 
4. Local government area
5. State 
6. Course 
7. Output the result in the order above '''

#My Profile with (Input function)
First_name = input("Enter your first name: ")
Middle_name = input("Enter your middle name: ")
Last_name = input("Enter your last name: ")
Local_government_area = input("Which Local Government are you from? ")
State = input("Which State are you from? ")
Course = input("What course are you studying? ")
print("*" * 50)
print("\n")

 #Output Function 
print(f"Your first name is {First_name}")
print(f"Your middle name is {Middle_name}")
print(f"Your last name is {Last_name}") 
print(f"You are from {Local_government_area} L.G.A")
print(f"You are from {State}")
print(f"You are studying {Course}")

print("\n")
print("*" * 50)

name = "Benneth Obiageri Goodluck"
print(f"my name is {name}")
x = 13
y = 14
print(x + y)
for i in range (1,100):
    print(i)
name = ["apple"]
for i in range(len(name)):
    print("fruit is good for you")

name = ("Oby", "Destiny", "Ada", "Nneka", "Oluomachi") 
print(name[0])