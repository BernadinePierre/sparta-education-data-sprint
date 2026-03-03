# Dictionaries --> Dicts organise data based on key/value pairs

# Dicts are mutable and dynamic

# Make a dictionary
my_dictionary = {
    "first_name": 'Barak',
    "last_name": "Obama",
    "address": "1600 Pennsylvania Ave."
}
print(my_dictionary)

# Get a value from a dict
print(my_dictionary["first_name"])
print(my_dictionary["address"])

# Change a value in a dict
my_dictionary["address"] = "123 Main St"
print(my_dictionary["address"])

# Add
my_dictionary["job"] = "President"
print(my_dictionary["job"])

print(my_dictionary.values())
print(my_dictionary.keys())

# Get key value pairs with items()
for keys, values in my_dictionary.items():
    print(keys, values)

# Delete a key/value pair
del my_dictionary["first_name"]
print(my_dictionary)