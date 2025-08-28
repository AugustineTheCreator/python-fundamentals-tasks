# This script demonstrates key Python list concepts.

# 1. List Creation:
#    Create a list with a mix of different data types.
my_list = [10, "hello", 3.14, "world", 50, "Python"]

# 2. Accessing and Slicing:
#    Access a single element using a positive index.
first_element = my_list[0]
print(f"The first element is: {first_element}")

#    Access an element from the end of the list using a negative index.
last_element = my_list[-1]
print(f"The last element is: {last_element}")

#    Get a sub-list (slice) from index 1 up to (but not including) index 4.
sub_list = my_list[1:4]
print(f"A slice of the list is: {sub_list}")

# 3. Modifying the List:
#    Add a new item to the end using the .append() method.
my_list.append("new_item")
print(f"After appending: {my_list}")

#    Remove an item using the .pop() method (removes the last item by default).
my_list.pop()
print(f"After popping the last item: {my_list}")

#    Change the value of an element at a specific index.
my_list[1] = "greetings"
print(f"After changing the element at index 1: {my_list}")

# 4. Using Built-in Functions:
#    For a list of numbers, we can use built-in functions to get information.
numbers = [10, 20, 5, 30, 15]
list_length = len(numbers)
list_sum = sum(numbers)
list_max = max(numbers)
list_min = min(numbers)

print(f"\nList of numbers: {numbers}")
print(f"The length of the list is: {list_length}")
print(f"The sum of the numbers is: {list_sum}")
print(f"The maximum number is: {list_max}")
print(f"The minimum number is: {list_min}")