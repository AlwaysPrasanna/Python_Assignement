#Write a program which accepts one number and prints all even numbers till that number.
#Input: 10
#Output: 2 4 6 8 10

def even(n):
    for n in range(2,n+1):
        if n % 2 == 0:
            print(n)

if __name__ == "__main__":
    n = int(input("Enter the number: "))
    even(n)