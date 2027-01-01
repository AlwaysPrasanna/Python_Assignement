# Write a lambda function which accepts one number and 
# returns True if divisible by 5.

a = int(input("Enter the number: "))

divisible = lambda a: True if (a % 5 == 0) else False

result = divisible(a)

print("Number is divisible by 5: ",result)