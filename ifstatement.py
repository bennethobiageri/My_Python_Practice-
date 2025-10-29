name = (input("Enter a name: "))
age = int(input("Enter your age: "))
country = str(input("Enter your country name: "))
new_country = country.lower()
if age >=  18 and new_country == "nigeria":
    print(f"Hi {name}, because you are {age} years old, and you are from {new_country}, You are eligible to vote")
elif age>= 18 and new_country != "Nigeria":
    print(f"Hi {name}, because are {age} years old, You are not a Nigerian, so you cannot vote!") 
else:
    print("You do not have the right to vote")  