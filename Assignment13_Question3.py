# Write a program which accepts one number and checks whether it is perfect number or not.

def perfect(no):
    total = 0
    for i in range(1,no):
        if no % i == 0:
            print(i)

            total = total + i

    print("total number: ",total)

    if total == no:
        print("It is perfect number")
    else:
        print("It is not perfect number")

if __name__ =="__main__":
    no = int(input("Enter the number: "))

perfect(no)