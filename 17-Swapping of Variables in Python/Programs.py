'''
Question 1: The Naive Method and Why It Fails

Write a program that:

- Assigns `a = 10` and `b = 20`, prints them, then performs the **naive swap**: `a = b` followed by `b = a`
- Prints the values after the swap 
- Resets `a = 10`, `b = 20` and demonstrates the failure again using a helper function `naive_swap(a, b)` that prints inside the function — showing that the values outside the function are also unchanged (local scope reminder)
'''
a = 10
b = 20
print("Before:", a, b)
a = b
b = a
print("After:", a, b)

def naive_swap(a, b):
    a = b
    b = a
    print("Inside function:", a, b)
naive_swap(a, b)
print("Outside function:", a, b) 

'''
Question 2: Temporary Variable Swap

Write a program that:

- Assigns `a = 10` and `b = 20`
- Uses a temporary variable `temp` to swap the values safely
- Prints `a` and `b` after the swap — confirming the swap worked
- Adds a comment explaining that the temp variable preserves `a`'s original value before it is overwritten
- Repeats the swap using a function `swap_with_temp(a, b)` that **returns** the swapped pair, and unpacks the result at the call site
- Adds a comment comparing the memory cost: two variables vs. three variables in memory (roughly 50% more storage), and when this matters
'''
temp = a
a = b
b = temp
print("After:", a, b)

def swap_with_temp(a, b):
    temp = a
    a = b
    b = temp
    return a, b
x, y = swap_with_temp(10, 20)
print("Function swap:", x, y)

'''
Question 3: Arithmetic and XOR Swaps (and Their Limits)

Write a program that:

- Assigns `a = 10` and `b = 20` and swaps using the **arithmetic method**: `a = a + b`, `b = a - b`, `a = a - b` — prints the result
- Repeats the swap on negative numbers and floats and comments on whether it still works
- Demonstrates the **overflow risk** by using very large integers (e.g., `a = 10**308`, `b = 10**308`) and comments on why `a + b` can become problematic
- Assigns `a = 10`, `b = 20` and swaps using the **XOR method**: `a = a ^ b`, `b = a ^ b`, `a = a ^ b` — prints the result
- Tries the XOR swap on floats inside a `try/except` and prints the resulting `TypeError` message
'''
# Arithmetic swap
a = 10
b = 20
print("Before:", a, b)
a = a + b   # a = 30
b = a - b   # b = 10
a = a - b   # a = 20
print("After (arithmetic):", a, b)

# With negatives and floats
a = -5
b = 3.5
a = a + b
b = a - b
a = a - b
print("After (negatives/floats):", a, b)

# Overflow risk with large ints
a = 10**308
b = 10**308
a = a + b
print("Large sum:", a)  

# XOR swap
a = 10
b = 20
print("Before:", a, b)
a = a ^ b
b = a ^ b
a = a ^ b
print("After (XOR):", a, b)

# XOR with floats fails
try:
    a = 10.5
    b = 20.5
    a = a ^ b
except TypeError as e:
    print("XOR TypeError:", e)

'''
Question 4: The Pythonic One-Liner — Tuple Packing & Unpacking

Write a program that:

- Assigns `a = 10` and `b = 20` and swaps them in a single line: `a, b = b, a` — prints the result
- Prints the tuple that would be created (`t = (b, a)` from fresh values) and shows the `id()`s before and after the swap to demonstrate rebinding
- Swaps three variables in one line (`a, b, c = c, a, b`) and prints the result — confirming the same mechanism generalizes
- Uses a function `pythonic_swap(a, b)` that returns `b, a` and unpacks at the call site, commenting on how this mirrors the one-liner
'''
a = 10
b = 20
print("Before:", a, b)
print("id(a) before:", id(a), "id(b) before:", id(b))
a, b = b, a
print("After:", a, b)
print("id(a) after:", id(a), "id(b) after:", id(b))

# The tuple that gets packed
a = 10
b = 20
t = (b, a)
print("Packed tuple:", t)

# Three-variable swap
a, b, c = 1, 2, 3
print("Before:", a, b, c)
a, b, c = c, a, b
print("After:", a, b, c)

# Function version
def pythonic_swap(a, b):
    return b, a
x, y = pythonic_swap(10, 20)
print("Function swap:", x, y)

'''
Question 5: Putting It All Together — Swap Method Comparison

Write a program that builds a comparison toolkit:

- Defines four swap functions, each with a docstring:
    - `swap_temp(a, b)` — temporary variable, returns `(a, b)`
    - `swap_arithmetic(a, b)` — addition/subtraction, returns `(a, b)`
    - `swap_xor(a, b)` — XOR, returns `(a, b)`
    - `swap_pythonic(a, b)` — `return b, a`
- Calls each with `(10, 20)` and prints the returned pair, confirming all produce the same result
- Calls `swap_xor()` with floats inside `try/except` and `swap_arithmetic()` with very large ints, commenting on which methods fail and why
- Prints a formatted **summary table** (using string formatting) with columns: Method | Extra Memory? | CPU Cost | Type Limits | Safe?
'''
def swap_temp(a, b):
    temp = a
    a = b
    b = temp
    return a, b

def swap_arithmetic(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b

def swap_xor(a, b):
    a = a ^ b
    b = a ^ b
    a = a ^ b
    return a, b

def swap_pythonic(a, b):
    return b, a
print("swap_temp:      ", swap_temp(10, 20))
print("swap_arithmetic:", swap_arithmetic(10, 20))
print("swap_xor:       ", swap_xor(10, 20))
print("swap_pythonic:  ", swap_pythonic(10, 20))

# Failure cases
try:
    swap_xor(10.5, 20.5)
except TypeError as e:
    print("XOR with floats:", e)
try:
    result = swap_arithmetic(10**308, 10**308)
    print("Arithmetic with large ints:", result)
except Exception as e:
    print("Arithmetic with large ints:", e)

# Summary table
print()
print(f"{'Method':<18}{'Extra Memory?':<16}{'CPU Cost':<12}{'Type Limits':<16}{'Safe?':<8}")
print("-" * 70)
print(f"{'Temporary':<18}{'Yes':<16}{'Low':<12}{'Any type':<16}{'Yes':<8}")
print(f"{'Arithmetic':<18}{'No':<16}{'Medium':<12}{'Numeric only':<16}{'Overflow risk':<8}")
print(f"{'XOR':<18}{'No':<16}{'Medium':<12}{'Integers only':<16}{'Yes':<8}")
print(f"{'Pythonic':<18}{'No':<16}{'Low':<12}{'Any type':<16}{'Yes':<8}")