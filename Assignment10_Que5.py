#Write a program which accepts one number and prints all odd numbers till that number.


def even(n):
    for n in range(1,n+1):
        if n % 2 == 1:
            print(n)

if __name__ == "__main__":
    n = int(input("Enter the number: "))
    even(n)