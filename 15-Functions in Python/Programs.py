'''
Question 1: Define, Call, and Reuse

Write a program that:

- Defines a function `greet(name)` that **returns** `"Hello, <name>!"`
- Calls it three times with different names and prints each result
- Defines a second function `shout(text)` that returns `text.upper() + "!"`
- Calls `shout(greet("Neha"))` and prints the result
'''
def greet(name):
    return "Hello, " + name + "!"
print(greet("Ramesh"))
print(greet("Suresh"))
print(greet("Mahesh"))
def shout(text):
    return text.upper() + "!"
print(shout(greet("Neha")))

'''
Question 2: Return vs. Print — Side by Side

Write a program that:

- Defines `add_print(a, b)` that **prints** `a + b` and has no `return`
- Defines `add_return(a, b)` that **returns** `a + b`
- Calls `add_print(2, 3)` and stores its result in `x` — prints `x` and its type
- Calls `add_return(2, 3)` and stores it in `y` — prints `y * 10`
- Defines `add_both(a, b)` that both prints **and** returns, and shows that `result = add_both(4, 5)` produces console output *and* a usable value
'''
def add_print(a,b):
    print(a+b)
def add_return(a, b):
    return a+b
x = add_print(2,3)
print(x)
print(type(x))
y = add_return(2,3)
print(y)
print(y * 10)
print(type(y))
def add_both(a, b):
    result = a + b
    print(result)
    return result
result = add_both(4, 5)
print(result)
print(result * 10)

'''
Question 3: Parameters Make Functions Dynamic (DRY)

Write a program that:

- Starts by writing the "repetitive" version: three separate blocks that compute and print the square of `4`, `7`, and `10` (no function) — this shows the DRY problem
- Defines `square(n)` that returns `n * n`
- Replaces the three blocks with three calls to `square()` and prints the results
- Defines `power(base, exponent)` returning `base ** exponent` and calls it with several argument pairs
'''
num = 4
result = num * num
print(result)
num = 7
result = num * num
print(result)
num = 10
result = num * num
print(result)
def square(n):
    return n * n
print(square(4))
print(square(7))
print(square(10))
def power(base, exponent):
    return base ** exponent
print(power(2,3))
print(power(3,4))
print(power(5,2))

'''
Question 4: Putting It All Together — A Function Toolkit

Write a program that builds a small reusable toolkit:

- Defines `add(a, b)`, `subtract(a, b)`, `multiply(a, b)`, and `divide(a, b)` — each with a docstring and each **returning** its result
- Has `divide()` return a clear error message (not print) when `b == 0`
- Defines `calculate(a, b)` that calls all four and **prints** a formatted report using the returned values
- Defines `average(numbers)` that returns the mean of a list, and calls it repeatedly with different lists
- Uses `square()` from Question 3's idea inside `calculate()` to also report `a²` and `b²`
- Prints `help()` for two of the functions and adds a comment explaining how these functions could be imported into another file for reuse
'''
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b
def square(n):
    return n * n
# Calculate function
def calculate(a, b):
    print("\n========== CALCULATION REPORT ==========")
    print("First Number:", a)
    print("Second Number:", b)
    # Calling arithmetic functions and using returned values
    print("Addition:", add(a, b))
    print("Subtraction:", subtract(a, b))
    print("Multiplication:", multiply(a, b))
    print("Division:", divide(a, b))
    # Using square() function
    print("Square of", a, ":", square(a))
    print("Square of", b, ":", square(b))
    print("=======================================")
# Average function
def average(numbers):
    if len(numbers) == 0:
        return "Error: List cannot be empty."
    return sum(numbers) / len(numbers)
calculate(10, 5)
calculate(20, 4)
calculate(15, 0)
print(average([10, 20, 30]))
print(average([5, 15, 25, 35]))
print(average([100, 200, 300]))
help(add)
help(average)