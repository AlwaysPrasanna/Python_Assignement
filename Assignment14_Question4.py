#Write a lambda function which accepts two numbers and 
# returns minimum number.

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

minimum = lambda a,b: a if (a<b) else b

result = minimum(a,b)

print("Minimum number is: ",result)