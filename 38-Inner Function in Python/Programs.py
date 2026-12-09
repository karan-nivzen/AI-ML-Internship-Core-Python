'''
1. Define and Call an Inner Function  
Write a Python program with an outer function `outer()` that defines an inner function `inner()` which prints "I am the inner function." Call `inner()` from within `outer()`, then call `outer()` from the global scope. Then attempt to call `inner()` directly from the global scope and document the error. 
'''
# def outer():
#     def inner():
#         print("I am the inner function.")
#     inner()
# outer()
# #y Trying to call inner directly
# try:
#     inner()
# except NameError:
#     print("Error: inner() cannot be accessed outside outer().")

'''
2. Return a Function Object (No Parentheses)  
Write a Python program where `outer()` defines and returns `inner` without calling it—`return inner` (no parentheses). Assign the returned function to a variable `my_func = outer()`, then invoke `my_func()` from the global scope. 
'''
# def outer():
#     def inner():
#         print("Hello from inner function.")
#     return inner
# my_func = outer()
# my_func()

'''
3. Return an Inner Function That Accepts Arguments  
Write a Python program where `outer()` returns an inner function `multiply_by(factor)` that accepts a parameter `factor` and returns `lambda x: x * factor`—or equivalently, defines a nested function that takes `factor` and returns the product. Assign the returned function to a variable (e.g., `times_three = outer(3)`) and call it with `10`. Then create `times_five = outer(5)` and call it with `10`.
'''
# def outer(factor):
#     def inner(x):
#         return x * factor
#     return inner
# times_three = outer(3)
# print(times_three(10))
# times_five = outer(5)
# print(times_five(10))

'''
4. Encapsulation: Hide the Helper Function  
Write a Python program that defines an outer function `calculate(a, b)` which contains two inner helper functions: `add(x, y)` and `multiply(x, y)`. The outer function returns the result of `add(a, b)` if a flag is set, otherwise `multiply(a, b)`—or simply returns a tuple of both results. Then verify that the helper functions `add` and `multiply` cannot be accessed from the global scope (attempt a direct call and document the `NameError`). 
'''
# def calculate(a, b):
#     def add(x, y):
#         return x + y
#     def multiply(x, y):
#         return x * y
#     return add(a, b), multiply(a, b)
# result = calculate(5, 3)
# print("Addition:", result[0])
# print("Multiplication:", result[1])
# #y Trying to access helper function
# try:
#     add(5, 3)
# except NameError:
#     print("Error: add() is not accessible outside calculate().")

'''
5. Create an outer function greeting() that defines an inner function say_hello(). The inner function should accept a name and print a greeting. Return the inner function and call it with different names.
'''
# def greeting():
#     def say_hello(name):
#         print("Hello", name)
#     return say_hello
# my_greeting = greeting()
# my_greeting("Rahul")
# my_greeting("Amit")
# my_greeting("Priya")