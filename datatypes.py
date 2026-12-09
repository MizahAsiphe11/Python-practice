# 2.1 Predict 10 types. 

print(type("I love programming"))   #string
print(type(45))                     #integer
print(type(45.6))                   #float  
print(type(34j))                    #complex
print(type(False))                  #boolean    
print(type(4 // 6))                 #float - incorrect
print(type(10 / 5))                 #integer - incorrect  
print(type("4564"))                 #string
print(type(33.0))                   #float
print(type(77.88))                  #float

# 2.2 Casting between types

print(int(2.8))        # My prediction: 2
print(int("3"))        # My prediction: "3"
print(float("4.2"))    # My prediction:  2 - incorrect 
print(float(1))        # My prediction:  0 - incorrect
print(str(2) + "5")    # My prediction:  25
print(int("7") + 1)    # My prediction:  8
print("7" + "1")       # My prediction:  71
print(2 + 3.0)         # My prediction:  5.0 - incorrect
print(round(2.8))      # My prediction:  3

# 2.3 Floats---------------------
# Bug 1: a string and a number cannot be joined with +
age = 36
print(f"I am {age}")
# Fix (use an f-string):


# Bug 2: the string is not a whole number
#number = int("hello")
number = len("hello")
print(number)
# Fix (what string could you use instead?):


# Bug 3: this prints the word "price" instead of the value
price = 49.99
# print("The price is price")
print(f"The price is R{price}")
# Fix (hint: variables go outside the quotes, or use an f-string):


# Bug 4: the user wants 8 but the program prints 7
# print(int(7.9))
print(round(7.9))
# Fix (hint: which function rounds?):