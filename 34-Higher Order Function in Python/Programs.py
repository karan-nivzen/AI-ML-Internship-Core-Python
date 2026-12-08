'''
1. Write Your First Higher Order Function  
Define two simple functions, `square(x)` that returns `x * x` and `cube(x)` that returns `x * x * x`. Then write a higher order function `operate(value, func)` that accepts a value and a function, applies the function to the value, and returns the result. Call `operate(5, square)` and `operate(5, cube)` and print both results. 
'''
# def square(x):
#     return x * x
# def cube(x):
#     return x * x * x
# def operate(value, func):
#     return func(value)
# print(operate(5, square))
# print(operate(5, cube))

'''
2. Functions as First-Class Citizens  
Write a Python program that defines `square` and `cube`, then assigns each to a variable (e.g., `op = square`) and calls the variable like a function. Then store both functions in a list `[square, cube]` and iterate over it, applying each to the number `4` and printing the result. 
'''
# def square(x):
#     return x * x
# def cube(x):
#     return x * x * x
# #y Assign functions to variables
# op = square
# print(op(4))
# op = cube
# print(op(4))
# #y Store functions in a list
# functions = [square, cube]
# for func in functions:
#     print(func(4))

'''
3. Apply a Function to a List of Values  
Extend the `operate` higher order function so it accepts a list of values and a function, loops through the list, applies the function to each element, and returns a new list of results. Test it with `operate([1, 2, 3, 4], square)` and `operate([1, 2, 3, 4], cube)`. 
'''
# def square(x):
#     return x * x
# def cube(x):
#     return x * x * x
# def operate(values, func):
#     result = []
#     for value in values:
#         result.append(func(value))
#     return result
# print(operate([1, 2, 3, 4], square))
# print(operate([1, 2, 3, 4], cube))

'''
4. Swap Behaviors Without Rewriting Logic  
Write a higher order function `apply_to_all(values, func)` and three operation functions: `double(x)` returning `x * 2`, `negate(x)` returning `-x`, and `is_even(x)` returning a boolean. Call `apply_to_all` three times with the same list `[1, 2, 3, 4]` but different functions. 
'''
# def double(x):
#     return x * 2
# def negate(x):
#     return -x
# def is_even(x):
#     return x % 2 == 0
# def apply_to_all(values, func):
#     result = []
#     for value in values:
#         result.append(func(value))
#     return result
# numbers = [1, 2, 3, 4]
# print(apply_to_all(numbers, double))
# print(apply_to_all(numbers, negate))
# print(apply_to_all(numbers, is_even))

'''
5. Debug a Function-Passing Mistake  
Consider this buggy program:
```python
def square(x):
    return x * x
def operate(value, func):
    return func(value)
result = operate(5, square())
print(result)
```
Predict the error before running it, then run it and document the message. Answer: why does `square()` (with parentheses) fail while `square` (without parentheses) works? Fix the program.
'''
# #y Correct solution
# def square(x):
#     return x * x
# def operate(value, func):
#     return func(value)
# result = operate(5, square)
# print(result)