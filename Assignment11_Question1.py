#Write a program which accepts one number and checks whether it is prime or not.
#Input: 11
#Output: Prime Number

def prime(num):
    if (num <= 1):
        print(num,"is not prime number")
    else:
        for i in range(2, num):
         if (num % i == 0):
            print(num,"is not prime number")
            break
        else:
            print(num,"is prime number")


if __name__ == "__main__":
    num = int(input("Enter a number: "))

prime(num)