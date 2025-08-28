# A list of names to check
names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Heidi", "Judy", "Mallory"]

# Initialize a counter for names longer than 5 characters
long_name_count = 0

# Loop through each name directly in the 'names' list
for name in names:
    # Check if the length of the name is greater than 5
    if len(name) > 5:
        # If it is, increment the counter
        long_name_count += 1

print(f"Out of the names in the list, {long_name_count} have a length of more than 5 characters.")