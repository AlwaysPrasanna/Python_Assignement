# Write a program which accepts one number and prints reverse of that number.
# Input: 123
# Output: 321

def reverse(num):
    reverse = 0
    while (num > 0):
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    print(reverse)

if __name__ == "__main__":
    num = int(input("Enter a number: "))

reverse(num)