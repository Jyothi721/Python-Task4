# List
numbers = [1, 2, 3, 4, 5]

# List comprehension
squares = [x**2 for x in numbers]
print("Squares:", squares)

# Tuple
coordinates = (10, 20)
print("Tuple:", coordinates)

# Set
unique_numbers = {1, 2, 2, 3, 4, 4, 5}
print("Unique values:", unique_numbers)

# Dictionary
student = {
    "name": "Jyothi",
    "age": 20,
    "course": "Python"
}

print("Student Details:")
for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary comprehension
square_dict = {x: x**2 for x in range(1, 6)}
print("Square Dictionary:", square_dict)
