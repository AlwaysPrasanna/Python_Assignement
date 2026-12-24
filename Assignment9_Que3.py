#Write a program which accepts one number and prints square of that number.
#Input: 5

def square(a):
    result = a * a
    return result

#    print("Square of the number: ",square)

a = int(input("Enter the number: "))

ans = square(a)

print("Square of the number: ",ans)