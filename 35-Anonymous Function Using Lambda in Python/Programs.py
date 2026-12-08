'''
1. Replace a Named Function with a Lambda  
Write a Python program that first defines a named function `square(x)` using `def` that returns `x * x`. Then create an equivalent anonymous function assigned to a variable using lambda syntax: `square_lambda = lambda x: x * x`. Call both with `5` and confirm they return `25`. 
'''
# #y Normal function
# def square(x):
#     return x * x
# #y Lambda function
# square_lambda = lambda x: x * x
# print(square(5))
# print(square_lambda(5))

'''
2. Multi-Parameter Lambda for Arithmetic  
Write a Python program that defines a lambda function accepting two parameters and returning their sum, e.g., `add = lambda a, b: a + b`. Call it with several pairs of numbers and print the results. Then create additional multi-parameter lambdas for multiplication and finding the larger of two numbers. 
'''
# #y Addition
# add = lambda a, b: a + b
# #y Multiplication
# multiply = lambda a, b: a * b
# #y Find larger number
# larger = lambda a, b: a if a > b else b
# print(add(10, 20))
# print(add(5, 15))
# print(multiply(4, 5))
# print(multiply(3, 6))
# print(larger(10, 20))
# print(larger(50, 30))

'''
3. Use a Lambda with a Higher Order Function  
Reuse the `operate(value, func)` higher order function concept: write `operate(value, func)` that applies `func` to `value`. Then call it three times, passing different lambdas inline—for squaring, cubing, and negating (e.g., `operate(4, lambda x: x * x)`). 
'''
# def operate(value, func):
#     return func(value)
# print(operate(4, lambda x: x * x))
# print(operate(4, lambda x: x * x * x))
# print(operate(4, lambda x: -x))

'''
4. Lambda vs. def: When to Use Which  
Write a Python program that processes a list of numbers `[1, 2, 3, 4, 5]` using the built-in `map()` function. Version A passes a lambda: `list(map(lambda x: x * 10, numbers))`. Version B defines a named function `times_ten(x)` and passes it to `map()`. Run both and confirm identical output. 
'''
# numbers = [1, 2, 3, 4, 5]
# #y Version A: Using lambda
# result1 = list(map(lambda x: x * 10, numbers))
# print(result1)
# #y Version B: Using normal function
# def times_ten(x):
#     return x * 10
# result2 = list(map(times_ten, numbers))
# print(result2)