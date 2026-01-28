def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    # First validate that input is a string
    if not isinstance(s, str):
        print(f"Error: Input must be a string, got {type(s).__name__}")
        return None
    
    # Method 1: Using slicing (most Pythonic approach)
    # The syntax [::-1] means:
    # - Start at the end of the string
    # - Move backward one character at a time
    # - Continue until the beginning
    reversed_string = s[::-1]
    
    return reversed_string


# Task 2
# Invoke the function "string_reverse" using the following scenarios:

print("Test 1: 'Hello World'")
result1 = string_reverse("Hello World")
print(f"Original: 'Hello World' -> Reversed: '{result1}'\n")

print("Test 2: 'Python'")
result2 = string_reverse("Python")
print(f"Original: 'Python' -> Reversed: '{result2}'")