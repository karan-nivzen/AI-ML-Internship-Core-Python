'''
1. Imperative vs. Declarative Filtering  
Write two versions of a program that filters even numbers from the list `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`:
- Version A (imperative) uses a `for` loop with an `if` condition, appending even numbers to a new list.
- Version B (declarative) uses `filter()` with a function and converts the result with `list()`.
Run both and confirm identical output. 
'''
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# #y Version A: Using for loop
# even = []
# for num in numbers:
#     if num % 2 == 0:
#         even.append(num)
# print("Using for loop:", even)
# #y Version B: Using filter()
# def is_even(num):
#     return num % 2 == 0
# result = list(filter(is_even, numbers))
# print("Using filter:", result)

'''
2. filter() with a Named Function  
Write a Python program that defines a function `is_even(num)` returning `True` or `False`. Use `filter(is_even, numbers)` on a list of numbers, and print the result both as a filter object and converted to a list via `list()`. 
'''
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# def is_even(num):
#     return num % 2 == 0
# result = filter(is_even, numbers)
# print(result)
# print(list(result))

'''
3. Replace the Named Function with a Lambda  
Rewrite the previous program using a lambda expression inline: `filter(lambda x: x % 2 == 0, numbers)`. Run both the named-function and lambda versions and confirm identical output. 
'''
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# #y Named function
# def is_even(num):
#     return num % 2 == 0
# result1 = list(filter(is_even, numbers))
# #y Lambda function
# result2 = list(filter(lambda x: x % 2 == 0, numbers))
# print("Named function:", result1)
# print("Lambda function:", result2)

'''
4. Filter with a Threshold Condition  
Write a Python program that filters a list of numbers `[5, 12, 8, 20, 3, 15, 7]` to keep only values greater than `10`, using `filter()` combined with a lambda. Then write a second filter that keeps only values that are both even and greater than `10` (use a lambda with a compound boolean expression). Print both filtered lists. 
'''
# numbers = [5, 12, 8, 20, 3, 15, 7]
# #y Numbers greater than 10
# result1 = list(filter(lambda x: x > 10, numbers))
# print("Greater than 10:", result1)
# #y Even numbers greater than 10
# result2 = list(filter(lambda x: x % 2 == 0 and x > 10, numbers))
# print("Even and greater than 10:", result2)