#Get the number from the user. 
a = float(input("Please enter first number: "))
b = float(input("Please enter second number: "))

#Calculation for the two numbers
print("Calculation results")
print(f"{a} + {b} = {a+b}")
print(f"{a} - {b} = {a-b}")
print(f"{a} * {b} = {a*b}")
print(f"{a} / {b} = {a/b}")
print(f"{a} // {b} = {a//b}")
print(f"{a} % {b} = {a%b}")
print(f"{a} ** {b} = {a**b}")

#Comparisons for the two numbers
print("Comparisons")
print("a > b:", a > b)
print("a == b:", a == b)
print("a != b:", a != b)
print("a <= b:", a <= b)
print("a is even:", a % 2 == 0)