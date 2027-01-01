# Write a lambda function which accepts two numbers and 
# returns maximum number.

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

max = lambda a,b : a if ( a > b) else b

result = max(a,b)

print(" Max no is:", result)





