# Write a program which accepts radius of circle and prints area of circle.

def area(r):
    pi = 3.14
    area = pi * r**2
    return area

if __name__ =="__main__":
    r = int(input("Enter the radius: "))

Result = area(r)
print("Area is ",Result)