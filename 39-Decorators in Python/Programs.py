'''
1. The greater_first Decorator  
Write a Python program with a function `divide(a, b)` that returns `a / b`. Then write a decorator `greater_first(func)` whose inner wrapper `wrap(a, b)` ensures the larger number is always passed as the first argument before calling the original function. Apply it with the `@greater_first` syntax and test `divide(2, 10)` to confirm it returns `5.0` instead of `0.2`. Then apply the same decorator to a `sub(a, b)` function and verify it works there too. 
'''
# def greater_first(func):
#     def wrap(a, b):
#         if a < b:
#             a, b = b, a
#         return func(a, b)
#     return wrap
# @greater_first
# def divide(a, b):
#     return a / b
# @greater_first
# def sub(a, b):
#     return a - b
# print("Division:", divide(2, 10))
# print("Subtraction:", sub(2, 10))

'''
2. Apply a Decorator Manually vs. with @ Syntax  
Write a Python program defining a decorator `log_deco(func)` whose wrapper prints the function name and arguments before calling the function, and prints the result afterward. Write a function `add(a, b)` and apply the decorator manually using `add = log_deco(add)`, then call `add(3, 4)`. Next, define a second function `subtract(a, b)` and apply the same decorator using the `@log_deco` syntax. Run both and confirm identical behavior. 
'''
# def log_deco(func):
#     def wrap(a, b):
#         print("Function:", func.__name__)
#         print("Arguments:", a, b)
#         result = func(a, b)
#         print("Result:", result)
#         return result
#     return wrap
# #y Manual decorator
# def add(a, b):
#     return a + b
# add = log_deco(add)
# print("Addition:")
# add(3, 4)
# #y Using @ syntax
# @log_deco
# def subtract(a, b):
#     return a - b
# print("\nSubtraction:")
# subtract(10, 5)

'''
3. Make the Decorator Handle *args and kwargs  
Write a generic decorator `log_deco(func)` whose wrapper uses `*args, kwargs` to accept any number and kind of arguments, prints them, calls `func(*args, kwargs)`, and returns the result. Apply it to three functions with different signatures: `add(a, b)`, `add_three(a, b, c)`, and `greet(name, greeting="Hello")`. Call each and confirm logging works for all. 
'''
# def log_deco(func):
#     def wrap(*args, **kwargs):
#         print("Function:", func.__name__)
#         print("Arguments:", args, kwargs)
#         result = func(*args, **kwargs)
#         print("Result:", result)
#         return result
#     return wrap
# @log_deco
# def add(a, b):
#     return a + b
# @log_deco
# def add_three(a, b, c):
#     return a + b + c
# @log_deco
# def greet(name, greeting="Hello"):
#     return greeting + " " + name
# print(add(3, 4))
# print()
# print(add_three(1, 2, 3))
# print()
# print(greet("Rahul"))

'''
4. Stack Two Decorators  
Write a Python program with two decorators: `greater_first` (ensures the larger number is the first argument) and `log_deco` (logs inputs and outputs). Apply both to a `divide(a, b)` function by stacking them (`@log_deco` above `@greater_first`). Test `divide(2, 10)` and observe the order in which the wrappers execute. Then reverse the stacking order and compare the output. 
'''
# def greater_first(func):
#     def wrap(a, b):
#         if a < b:
#             a, b = b, a
#         return func(a, b)
#     return wrap
# def log_deco(func):
#     def wrap(a, b):
#         print("Before function:", a, b)
#         result = func(a, b)
#         print("After function:", result)
#         return result
#     return wrap
# #y First order
# @log_deco
# @greater_first
# def divide(a, b):
#     return a / b
# print("First order:")
# print(divide(2, 10))
# #y Reverse order
# @greater_first
# @log_deco
# def divide2(a, b):
#     return a / b
# print("\nReverse order:")
# print(divide2(2, 10))

'''
5. Write a decorator log_deco that accepts any number of arguments. Apply it to a function multiply(a, b, precision=2). Print the function name, arguments, and result. Test it with different precision values.
'''
# def log_deco(func):
#     def wrap(*args, **kwargs):
#         print("Function:", func.__name__)
#         print("Arguments:", args, kwargs)
#         result = func(*args, **kwargs)
#         print("Result:", result)
#         return result
#     return wrap
# @log_deco
# def multiply(a, b, precision=2):
#     return round(a * b, precision)
# print(multiply(2.5, 3.5))
# print()
# print(multiply(2.5, 3.5, precision=3))