# Write a lambda function which accepts three numbers and 
# returns largest number.

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))

compare = lambda a,b,c : a if (a> b and  a  > c) else ( b if (b > c and b > a)else c)

result = compare (a,b,c)

print("Largest number is: ",result)