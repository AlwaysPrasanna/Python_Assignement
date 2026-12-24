#Write a program which accepts one number and checks whether it is divisible by 3 and 5
#Input: 15
#Output: Divisible by 3 and 5

def divisible(a):
    if(a % 3 == 0 and a % 5 == 0):
        print("the number is divisible by 3 and 5")
    else:
        print(" the number is not divisible by 3 and 5")

a = int(input("Enter the number: "))

divisible(a)
    