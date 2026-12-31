# Write a program which accepts one number and prints binary equivalent.

def binary(no):
    result = " "
    if no == 0:
        print("Binary is 0")
        return

    while no > 0:
        reminder = no % 2
        no = no // 2
        result = str(reminder) + result
    print("Binary number: ", result)

if __name__ =="__main__":
    no = int(input("Enter the number: "))
    binary(no)