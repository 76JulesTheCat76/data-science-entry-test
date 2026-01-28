def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Check if both inputs are numeric (int or float)
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        # Swap values using tuple unpacking
        # This is the standard Pythonic way to swap variables
        x, y = y, x
        
        # Print the swapped values as required
        print(f"Swapped values: x = {x}, y = {y}")
    else:
        # Return -1 if either input is not numeric
        return -1

# Task 2
# Invoke the function "swap" using the following scenarios:

print("Testing 'Apple', 10:")
result = swap("Apple", 10)  # First value is not numeric
if result == -1:
    print("Result: -1 (Invalid input - non-numeric value)\n")

print("Testing 9, 17:")
swap(9, 17)  # Both values are numeric - function will print result