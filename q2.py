def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    # First check if the input 'lst' is actually a list
    if not isinstance(lst, list):
        # If not a list, we should handle this case
        # Returning None or raising an error would be appropriate
        print("Error: First argument must be a list")
        return None
    
    # Method 1: Using list comprehension (Pythonic approach)
    # This creates a new list where we replace find_val with replace_val
    # For each item in lst, if item equals find_val, use replace_val, otherwise keep original item
    result = [replace_val if item == find_val else item for item in lst]
    
    return result


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:

print("Test 1: [1, 2, 3, 4, 2, 2], 2, 5")
result1 = find_and_replace([1, 2, 3, 4, 2, 2], 2, 5)
print(f"Original: [1, 2, 3, 4, 2, 2] -> Modified: {result1}\n")

print("Test 2: ['apple', 'banana', 'apple'], 'apple', 'orange'")
result2 = find_and_replace(["apple", "banana", "apple"], "apple", "orange")
print(f"Original: ['apple', 'banana', 'apple'] -> Modified: {result2}")