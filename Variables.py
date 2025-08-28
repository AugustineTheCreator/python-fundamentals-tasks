# A simple script demonstrating variable, memory, and type concepts.

# 1. Variable Assignment and Memory:
# Assign the value 10 to a variable. This creates a "tag"
# called 'num1' that points to the memory location of the value 10.
num1 = 10

# Assign the same value to another variable. Python is efficient and
# will point 'num2' to the same memory location as 'num1'.
num2 = 10

# Use the id() function to confirm they share the same memory address.
print(f"ID of num1: {id(num1)}")
print(f"ID of num2: {id(num2)}")
print(f"Do num1 and num2 share the same ID? {id(num1) == id(num2)}")

# Now, reassign num2 to a new value. It will now point to a new
# memory location, and its ID will be different.
num2 = 20
print(f"\nAfter reassigning num2:")
print(f"ID of num1: {id(num1)}")
print(f"ID of num2: {id(num2)}")
print(f"Do num1 and num2 still share the same ID? {id(num1) == id(num2)}")

# 2. Variable Types:
# Use the type() function to determine the data type of a variable.
message = "Hello, Python"
pi = 3.14

print(f"\nThe type of '{num1}' is: {type(num1)}")
print(f"The type of '{message}' is: {type(message)}")
print(f"The type of '{pi}' is: {type(pi)}")