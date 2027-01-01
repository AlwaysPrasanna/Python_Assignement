# Write a lambda function which accepts one number and 
# returns True if number is even otherwise False. 

a = int(input("Enter the number: "))

no = lambda a : True if (a % 2 == 0) else False

result = no(a)

print("Result is: ",result)