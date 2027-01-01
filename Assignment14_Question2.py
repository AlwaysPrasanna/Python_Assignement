# Write a lambda function which accepts one number and
#  returns cube of that number.

cube = lambda x : x ** 3

x = int(input("Enter the number: "))

result = cube(x)

print("Cube is: ",result)