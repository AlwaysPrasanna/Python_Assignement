# Write a program which accepts marks and displays grade.
# • ≥ 75 → Distinction
# • ≥ 60 → First Class
# • ≥ 50 → Second Class
# • < 50 → Fail

def grade(no):
    if no >= 75:
        print("Destinction")
    elif no >= 60:
        print(" First class")
    elif no >= 50:
        print("Second class")
    else:
        print("Fail")
       

if __name__ =="__main__":
    no = int(input("Enter the number: "))
    
    grade(no)