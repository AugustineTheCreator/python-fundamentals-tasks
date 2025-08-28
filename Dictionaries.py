# Create a dictionary to store a person's information
person = {
    "name": "Augustine",
    "age": 30,
    "city": "Benin City"
}

print("Original Dictionary:")
print(person)
print("-" * 20)

# Access values by their key
print(f"Name: {person['name']}")
print(f"Age: {person['age']}")
print(f"City: {person['city']}")
print("-" * 20)

# Add a new key-value pair
person["email"] = "augustine@example.com"
print("After adding a new key 'email':")
print(person)

# Update the value for an existing key
person["age"] = 31
print("\nAfter updating the 'age' value:")
print(person)
print("-" * 20)

# Loop through a dictionary to get keys and values
print("Iterating through keys and values:")
for key, value in person.items():
    print(f"{key}: {value}")