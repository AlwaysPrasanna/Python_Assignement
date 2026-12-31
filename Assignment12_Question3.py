# Write a program which accepts two numbers and prints addition, subtraction,
# multiplication and division.

def operations(A,B):
    Sum = A + B
    print("Addition is:",Sum)

    Sub = A - B
    print("Sub is:",Sub)

    Multi = A * B
    print("Multiplication is:",Multi)

    if B != 0:
        Div = A / B
        print("Division is:",Div)
    else:
        print("Division by 0 is not allowed")


if __name__ =="__main__":
    A = int(input("Enter the first number: "))

    B = int(input("Enter the second number: "))

operations(A,B)