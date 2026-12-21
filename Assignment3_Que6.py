import sys

x = input("Enter a value: ")

print("Data Type:", type(x))
print("Memory Address:", id(x))
print("Size in Bytes:", sys.getsizeof(x))