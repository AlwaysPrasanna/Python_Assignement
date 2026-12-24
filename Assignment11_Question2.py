# Write a program which accepts one number and prints count of digits in that number.
# Input: 7521
# Output: 4

def count(num):
    count = 0
    while (num > 0):
        num = num // 10
        count += 1

    print(count)

if __name__ == "__main__":
    num = int(input("Enter a number: "))

count(num)