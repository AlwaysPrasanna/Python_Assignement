#Write a program which contains one function ChkGreater() that accepts two numbers
#and prints the greater number.
#Input: 10 20
#Output: 20 is greater

def chkGreater(a,b):
    if(a>b):
        print(a,"is greater number")
    elif(b>a):
        print(b,"is greater number")
    else:
        print("Both number is equal")

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

chkGreater(a,b)


