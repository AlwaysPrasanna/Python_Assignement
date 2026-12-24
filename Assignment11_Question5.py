# Write a program which accepts one number and checks whether it is palindrome or not.
# Input: 121
# Output: Palindrome

def reverse(num):
    original = num
    reverse = 0
    while (num > 0):
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    print(reverse)

    if(original == reverse):
        print("It is palindrome")
    else:
        print("It is not palindrome")


if __name__ == "__main__":
    num = int(input("Enter a number: "))

reverse(num)