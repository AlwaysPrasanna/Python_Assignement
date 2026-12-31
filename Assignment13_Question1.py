# Write a program which accepts length and width of rectangle and prints area.

def area(L,W):
    area = L * W
    return area

if __name__ =="__main__":
    L = int(input("Enter the length: "))

    W = int(input("Enter the width: "))

Result = area(L,W)
print("Area is ",Result)