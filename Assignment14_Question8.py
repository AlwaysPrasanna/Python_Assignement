# Write a lambda function which accepts two numbers and returns addition.

addition = lambda a,b : a + b

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

result = addition(a,b)

print("Addition is: ",result)