#Write a program which accepts one number and prints sum of first N natural numbers.
#Input: 5
#Output: 15

def sum(n):
    i = 1
    total = 0

    while i <= n:
        total = total + i
        i += 1
        print(total)

if __name__ == "__main__":
    n = int(input("Enter the number: "))
    sum(n)