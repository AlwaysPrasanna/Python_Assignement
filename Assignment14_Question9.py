# Write a lambda function which accepts one number and 
# returns square of that number.

multiplication= lambda a,b : a* b

a = int(input("Enter the first number: "))

b = int(input("Enter the second number: "))

result =  multiplication(a,b)

print("Multiplicatiom is: ",result)