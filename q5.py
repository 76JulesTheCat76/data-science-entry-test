def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    # First check if both inputs are numeric (int or float)
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        print("Error: Both arguments must be numeric (int or float)")
        return None
    
    # Check if divisor is zero (division by zero is undefined)
    if divisor == 0:
        print("Error: Divisor cannot be zero")
        return None
    
    # Check divisibility using modulo operator (%)
    # If remainder is 0, then num is divisible by divisor
    if num % divisor == 0:
        return True
    else:
        return False


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:

print("Test 1: 10, 2")
result1 = check_divisibility(10, 2)
print(f"Is 10 divisible by 2? {result1}\n")

print("Test 2: 7, 3")
result2 = check_divisibility(7, 3)
print(f"Is 7 divisible by 3? {result2}")