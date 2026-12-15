a = input("Enter your name: ")
print("Hello, " + a)

a = input("Enter number 1 : ")
b = input("Enter number 2 : ")
print("Sum of two numbers is : ", a + b)  # This will now add the numbers as strings, not as numbers
print("Sum of two numbers is : ", float(a) + float(b))  # This will now add the numbers as floats

#or

a = int(input("Enter number 1 : "))
b = int(input("Enter number 2 : "))
print("Sum of two numbers is : ", a + b) #this will now add the numbers as integers