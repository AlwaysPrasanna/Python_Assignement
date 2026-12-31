# 5. Write a program which accepts one number and prints that many numbers in reverse order.

def number(no):
    for i in range(no,0,-1):
        #print("Range: ",i)
        print(i, end=" ")


if __name__ =="__main__":
    no = int(input("Enter the number: "))

number(no)