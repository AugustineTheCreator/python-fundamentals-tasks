# A list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Use a for loop to iterate through each number in the list
print("Even numbers in the list:")
for number in numbers:
    # Use the modulo operator (%) to check if the number is even
    # A number is even if the remainder when divided by 2 is 0
    if number % 2 == 0:
        # If the condition is true, print the number
        print(number)

# The same task using the range() function
print("\nEven numbers from 1 to 10 (using range):")
for i in range(1, 11):
    if i % 2 == 0:
        print(i)