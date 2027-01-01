# Write a lambda function which accepts one number and 
# returns square of that number.

square = lambda x : x * x

x = int(input("Enter the number: "))

result = square(x)

print("Square is: ",result)