# Dictionary → A changeable, unordered collection of unique key:value pairs fast
# Because using hashing allows us to access a value quickly

# Creating a dictionary of country capitals
capitals = {
    'USA': 'Washington DC',
    'India': 'New Delhi',
    'China': 'Beijing',
    'Russia': 'Moscow'
}

# Accessing a value using key
print(capitals['Russia'])            # Output: Moscow

# Accessing a key that may not exist using get() method
print(capitals.get('Germany'))       # Output: None

# Getting all keys in the dictionary
print(capitals.keys())

# Getting all values in the dictionary
print(capitals.values())

# Getting all key-value pairs as tuples
print(capitals.items())

# ###############################################################

# Updating dictionary: adding new key or changing existing key
capitals.update({'Germany': 'Berlin'})   # Add new key-value pair
capitals.update({'USA': 'Las Vegas'})    # Update value of existing key

# Removing an item using pop()
capitals.pop('China')                     # Removes 'China' from dictionary

# Clearing all items from dictionary
capitals.clear()                          # Empties the dictionary

# Iterating through dictionary items
for key, value in capitals.items():
    print(key, value)
