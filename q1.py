from numbers import Number


def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    if not isinstance(x, Number) or not isinstance(y, Number):
        return -1

    x, y = y, x
    print(f"Swapped values: x = {x}, y = {y}")
    return x, y


# Task 2
# Invoke the function "swap" using the following scenarios:
print("Scenario 1:", swap("Apple", 10))
print("Scenario 2:", swap(9, 17))
