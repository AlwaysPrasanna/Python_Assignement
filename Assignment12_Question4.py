# Write a program which accepts one number and prints that many numbers starting from 1.

def number(no):
    for i in range(1,no +1):
        #print("Range: ",i)
        print(i, end=" ")


if __name__ =="__main__":
    no = int(input("Enter the number: "))

number(no)