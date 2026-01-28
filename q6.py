def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    # Initialize index for while loop
    i = 0
    
    # While loop to iterate through the list
    while i < len(lst):
        # Check if current element is negative (less than 0)
        if lst[i] < 0:
            return lst[i]  # Return first negative number found
        i += 1  # Move to next index
    
    # If loop completes without finding a negative
    return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:

print("Test 1: [3, 5, -1, 7, -2, 8]")
result1 = find_first_negative([3, 5, -1, 7, -2, 8])
print(f"First negative number: {result1}\n")

print("Test 2: [2, 10, 7, 0]")
result2 = find_first_negative([2, 10, 7, 0])
print(f"First negative number: {result2}")