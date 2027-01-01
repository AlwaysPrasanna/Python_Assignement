# Write a program which accept N numbers from user and store it into List. Accept one another
#number from user and return frequency of that number from List.

number = []
Addition = 0

n = int(input("Enter the number of element: "))

for i in range (n):
    num = int(input("Enter the number: "))
    number.append(num)

print("Number: ",number)

count = number.count(int(input("Enter the number from list: ")))

print("Frequency  of number: ",count)

