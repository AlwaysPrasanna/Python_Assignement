# Write a program which accepts one number and prints sum of digits.
# Input: 123
# Output: 6

def add(num):
    total = 0
    while (num > 0):
        add = num % 10
        total = total + add 
        num = num // 10

    print(total)

if __name__ == "__main__":
    num = int(input("Enter a number: "))

add(num)