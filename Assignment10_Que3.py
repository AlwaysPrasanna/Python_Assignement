#Write a program which accepts one number and prints factorial of that number.
#Input: 5
#Output: 120

def factorial(n):
    factorial = 1

    for n in range(n,0,-1):
        factorial = factorial * n

    print(factorial)


if __name__ == "__main__":
    n = int(input("Enter the number: "))
    factorial(n)