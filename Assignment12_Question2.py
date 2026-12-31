# Write a program which accepts one number and prints its factors.

def factor(No):
    for i in range(1, No + 1):
         if No % i == 0:
             print("Factor: ",i)


if __name__ =="__main__":
    No = int(input("Enter the number: "))

factor(No)