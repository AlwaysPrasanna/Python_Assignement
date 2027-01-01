# Write a program which accept N numbers from user and 
# store it into List. Return addition of all elements from that List.

number = []
Addition = 0

n = int(input("Enter the number of element: "))

for i in range (n):
    num = int(input("Enter the number: "))
    number.append(num)

print("Number: ",number)

Addition = sum(number)

print("Addition is: ", Addition)
