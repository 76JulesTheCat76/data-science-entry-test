def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    # Check if the key already exists in the dictionary
    if key in dct:
        # Print the original value as required when key exists
        print(f"Key '{key}' already exists with value: {dct[key]}")
        # Update the value for the existing key
        dct[key] = value
    else:
        # If key doesn't exist, add the new key-value pair
        dct[key] = value
    
    # Return the updated dictionary
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:

print("Test 1: {}, 'name', 'Alice'")
result1 = update_dictionary({}, "name", "Alice")
print(f"Updated dictionary: {result1}\n")

print("Test 2: {'age': 25}, 'age', 26")
result2 = update_dictionary({"age": 25}, "age", 26)
print(f"Updated dictionary: {result2}")