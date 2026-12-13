# Greeter that asks for the users name and age.
name = input("What is your name? ")
age = int(input("How old are you? "))

print(f"My name is {name} and I am {age}")

# Greeter that asks for the users age and calculates the age in days.
age = int(input("Please enter your age? "))
ageInDays = age * 365

print(f"You are {ageInDays} days old")

# Tip calculator that asks for the bill and percentage. 
billAmount = float(input("How much is the total bill? "))
tipPercentage = 10/100
totalTipAmount = billAmount * tipPercentage

print(f"The tip amoun is R{totalTipAmount}")
