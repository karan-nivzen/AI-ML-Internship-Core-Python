'''
Question 1: Hardcoded vs. Dynamic Input
Write a program that:
- First uses **hardcoded values** `a = 5` and `b = 7`, prints their sum, and adds a comment noting that the program always produces the same result
- Rewrites the program using `input()` to ask for two numbers, with clear prompts like `"Enter the first number: "` and `"Enter the second number: "`
- Runs the input version and prints the result, then comments on why the program is now **dynamic** (different inputs → different outputs)
- Removes the prompt text (uses bare `input()`) and adds a comment explaining why the program appears to **freeze** from the user's perspective — bridging the developer's view vs. user's view
'''
a = 5
b = 7
print("Hardcoded sum:", a + b)

a = input("Enter the first number: ")
b = input("Enter the second number: ")
print("Dynamic result:", a + b)

a = input()
b = input()
print("Bare input result:", a + b)

'''
Question 2: The String-by-Default Trap
Write a program that:
- Asks for two numbers using `input()` and stores them in `a` and `b`
- Prints `a + b`, the `type()` of both, and the result — demonstrating the **concatenation bug** (e.g., `5` and `7` → `"57"`)
- Prints `a + b` again after converting with `int()` — showing the correct numeric sum
- Tests with `float()` as well and comments on when to use each converter
- Wraps the conversion in a `try/except ValueError` and prints a friendly message if the user types non-numeric text (e.g., "abc")
'''
a = input("Enter first number: ")
b = input("Enter second number: ")

print("a + b (string):", a + b)
print("type(a):", type(a), "type(b):", type(b))

a = int(a)
b = int(b)
print("a + b (int):", a + b)

x = float(input("Enter a float: "))
y = float(input("Enter another float: "))
print("x + y (float):", x + y)

try:
    n = int(input("Enter a number: "))
    print("You entered:", n)
except ValueError:
    print("That was not a valid number.")

'''
Question 3: Prompt Design and Data Conversion Together
Write a program that:
- Asks for the user's **name** (string), **age** (int), and **height in meters** (float) — each with a clear, descriptive prompt
- Prints a formatted introduction using all three values, e.g., `"Alice is 30 years old and 1.75 m tall."`
- Computes and prints the age in months (`age * 12`) and the height in centimeters (`height * 100`), showing that conversion enabled the math
- Demonstrates what happens if you forget to convert `age` — comments on the resulting `TypeError` when multiplying a string
'''
name = input("Enter your name: ")
age = int(input("Enter your age (whole number): "))
height = float(input("Enter your height in meters (e.g. 1.75): "))

print(f"{name} is {age} years old and {height} m tall.")
print("Age in months:", age * 12)
print("Height in cm:", height * 100)

# Forgetting to convert age
age_str = input("Enter your age again: ")
try:
    print("Age x 12 (no conversion):", age_str * 12)
except TypeError as e:
    print("TypeError:", e)

'''
Question 4: String Input and Slicing for Memory
Write a program that:
- Asks the user to enter a **word** and stores it in `word`
- Prints the full word, its length via `len()`, and its first character via `word[0]`
- Extracts only the first character into `initial = word[0]` and prints `initial`, adding a comment explaining that only one character is now stored instead of the entire string
- Asks for a **sentence** and extracts the first and last characters using positive and negative indexing (`s[0]`, `s[-1]`)
- Prints a formatted result like `"Initial: A, Last character: z"` and comments on memory savings when only a slice is needed
'''
word = input("Enter a word: ")
print("Word:", word)
print("Length:", len(word))
print("First character:", word[0])

initial = word[0]
print("Initial only:", initial)

s = input("Enter a sentence: ")
print(f"Initial: {s[0]}, Last character: {s[-1]}")

'''
Question 5: Putting It All Together — Interactive Calculator
Write a program that builds a small interactive calculator:
- Defines `get_number(prompt)` — asks for input, converts to `float`, and retries on `ValueError` with a friendly message (docstring included)
- Defines `get_operator()` — asks for one of `+`, `-`, `*`, `/` and validates the choice, retrying on invalid input
- Defines `calculate(a, op, b)` — returns the result, handling division by zero with a clear message (not a crash)
- In the main flow: collect two numbers and an operator, call `calculate()`, and print a formatted result line
- Prints `help(get_number)` to show the docstring
'''
def get_number(prompt):
    """Ask for a number, convert to float, retry on invalid input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Please try again.")

def get_operator():
    """Ask for an operator (+, -, *, /) and validate it."""
    while True:
        op = input("Enter operator (+, -, *, /): ")
        if op in ("+", "-", "*", "/"):
            return op
        print("Invalid operator. Please try again.")

def calculate(a, op, b):
    """Return the result of a op b, handling division by zero."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return "Error: division by zero"
        return a / b

a = get_number("Enter first number: ")
op = get_operator()
b = get_number("Enter second number: ")

result = calculate(a, op, b)
print(f"{a} {op} {b} = {result}")

help(get_number)