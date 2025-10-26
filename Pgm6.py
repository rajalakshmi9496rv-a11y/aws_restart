import math



integer_num = 10
float_num = 3.14
complex_num = 2 + 3j


name = "Pragya"


fruits = ["apple", "banana", "cherry"]


student = {
    "name": "Sneha",
    "age": 20,
    "course": "Python Programming"
}


print("List of fruits:")
for fruit in fruits:
    print(fruit)
    
    
if integer_num > 5:
    print(f"{name} has a number greater than 5")
else:
    print(f"{name} has a number less than or equal to 5")
    
    
square_root = math.sqrt(float_num)
print(f"The square root of {float_num} is {square_root}")


print("Student Information:")
print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])
    