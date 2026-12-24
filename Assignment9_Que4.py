#Write a program which accepts one number and prints cube of that number.

def cube(a):
    result = a*a*a
    return result

a = int(input("Enter the number: "))

ans = cube(a)

print("cube of the number: ",ans)
