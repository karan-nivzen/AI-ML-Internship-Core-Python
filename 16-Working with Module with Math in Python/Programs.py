'''
Question 1: Import the Whole Module vs. Import Specific Functions

Write a program that:

- Uses `import math` and calls `math.sqrt(16)` and `math.ceil(4.2)` — prints both results
- Rewrites the same calls using `from math import sqrt, ceil` and calls `sqrt(16)` and `ceil(4.2)` directly
- Tries calling `sqrt(25)` **before** importing anything and captures the `NameError` with a `try/except`, printing a message explaining that `sqrt` is not a built-in
'''
# try:
#     print(sqrt(25))
# except NameError:
#     print("Error: sqrt is not defined.")
#     print("sqrt() is not a built-in Python function.")

import math
print("\nUsing import math:")
print("Square root of 16:", math.sqrt(16))
print("Ceiling of 4.2:", math.ceil(4.2))

from math import sqrt, ceil
print("Square root of 16:", sqrt(16))
print("Ceiling of 4.2:", ceil(4.2))


'''
Question 2: Aliasing Modules for Convenience

Write a program that:

- Imports the module as `import math as m`
- Calls `m.sqrt(81)`, `m.ceil(3.1)`, and `m.pow(2, 5)` — prints each result
- Imports a second alias `import math as M` in the same file and shows both `m.sqrt(4)` and `M.sqrt(4)` work independently
- Rewrites one call in the fully qualified style (`import math` → `math.sqrt`) 
'''
import math as m
print(m.sqrt(81))
print(m.ceil(3.1))
print(m.pow(2,5))

import math as M
print(m.sqrt(4))
print(M.sqrt(4))

import math
print(math.sqrt(64))

'''
Question 3: Exploring the `math` Module with `help()`

Write a program that:

- Imports `math`
- Calls `help(math)` 
- Calls `help(math.sqrt)` and `help(math.ceil)` — prints the documentation for each
- Accesses a docstring directly with `print(math.sqrt.__doc__)`
- Uses `dir(math)` to print the list of names in the module, then filters it with a list comprehension to show only names starting with `"s"` (e.g., `sqrt`, `sin`, `sinh`)
'''
import math
help(math)
help(math.sqrt)
print("\n========== HELP(math.ceil) ==========")
help(math.ceil)
print(math.sqrt.__doc__)
print(dir(math))
s_names = [name for name in dir(math) if name.startswith("s")]
print(s_names)

'''
Question 4: `ceil` vs. Normal Rounding vs. `floor`

Write a program that:

- Imports `ceil`, `floor`, and `pow` from `math`
- Tests `ceil()` on `4.0`, `4.1`, `4.5`, `4.9`, and `-4.5` — prints each result
- Tests `floor()` on the same values — prints each result
- Compares with Python's built-in `round()` on the same values and prints a side-by-side line for each
- Calls `pow(2, 10)` and compares with the `**` operator and the built-in `pow()` 
'''
from math import ceil, floor, pow
numbers = [4.0, 4.1, 4.5, 4.9, -4.5]

for num in numbers:
    print("\nNumber:", num)
    print("Ceil:", ceil(num))
    print("Floor:", floor(num))
    print("Round:", round(num))
print("\n========== SIDE-BY-SIDE COMPARISON ==========")

print("Number    Ceil    Floor    Round")
for num in numbers:
    print(num, "      ", ceil(num), "      ", floor(num), "      ", round(num))
result1 = pow(2, 10)
result2 = 2 ** 10
result3 = __builtins__.pow(2, 10)

print("math.pow(2, 10):", result1)
print("2 ** 10:", result2)
print("Built-in pow(2, 10):", result3)
'''
Question 5: Putting It All Together — A Math Module Toolkit

Write a program that builds a small reusable toolkit using the `math` module:

- Uses `from math import sqrt, ceil, floor, pow, pi`
- Defines `circle_area(radius)` returning `pi * radius ** 2` (docstring included)
- Defines `hypotenuse(a, b)` returning `sqrt(a ** 2 + b ** 2)` (docstring included)
- Defines `ceil_divide(a, b)` returning `ceil(a / b)` and tests it on `(10, 3)` and `(10, 4)`
- Defines `report(a, b)` that **prints** a formatted report using all the returned values (area, hypotenuse, ceil-divide, `pow(a, b)`)
- Ends by calling `help(hypotenuse)` to show its docstring
'''
from math import sqrt, ceil, floor, pow, pi
def circle_area(radius):
    return pi * radius ** 2
def hypotenuse(a, b):
    return sqrt(a ** 2 + b ** 2)
def ceil_divide(a, b):
    return ceil(a / b)
print("Ceiling Division:")
print(ceil_divide(10, 3))
print(ceil_divide(10, 4))
def report(a, b):
    """Prints a formatted mathematical report."""
    print("\n========== MATH TOOLKIT REPORT ==========")
    # Calculate circle area using a as radius
    area = circle_area(a)
    # Calculate hypotenuse using a and b
    hyp = hypotenuse(a, b)
    # Calculate ceiling division
    division = ceil_divide(a, b)
    # Calculate power
    power_result = pow(a, b)
    # Display all returned values
    print("First Number:", a)
    print("Second Number:", b)
    print("Circle Area:", area)
    print("Hypotenuse:", hyp)
    print("Ceiling Division:", division)
    print("Power:", power_result)
    print("=========================================")
# Calling report() with different arguments
report(3, 4)
report(5, 12)
# 5. Displaying Function Documentation
help(hypotenuse)