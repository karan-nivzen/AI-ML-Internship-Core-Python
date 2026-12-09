'''
1. The Classic filter → map → reduce Pipeline  
Write a Python program that starts with the list `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`. Use `filter` to extract even numbers, `map` to double each of them, and `reduce` (imported from `functools`) to sum the results into a single value. Perform each separately, assigning intermediate results to variables, and print after each step. Verify the final answer is `60` (2+4+6+8+10 doubled = 4+8+12+16+20). 
'''
from functools import reduce
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# #y 1: Filter even numbers
# even = list(filter(lambda x: x % 2 == 0, numbers))
# print("Even numbers:", even)
# #y 2: Double each number
# doubled = list(map(lambda x: x * 2, even))
# print("Doubled numbers:", doubled)
# #y 3: Find sum
# result = reduce(lambda a, b: a + b, doubled)
# print("Final sum:", result)

'''
2. Named Functions First, Then Lambdas  
Write the pipeline from Question 1 twice. Version A defines named functions: `is_even(n)`, `double_it(n)`, and `sum_it(a, b)`, passing them to `filter`, `map`, and `reduce`. Version B replaces all three with inline lambda expressions. Run both and confirm identical output.
'''
# from functools import reduce
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# #y Version A: Named functions
# def is_even(n):
#     return n % 2 == 0
# def double_it(n):
#     return n * 2
# def sum_it(a, b):
#     return a + b
# even = list(filter(is_even, numbers))
# doubled = list(map(double_it, even))
# result1 = reduce(sum_it, doubled)
# print("Named functions result:", result1)
# #y Version B: Lambda functions
# even = list(filter(lambda n: n % 2 == 0, numbers))
# doubled = list(map(lambda n: n * 2, even))
# result2 = reduce(lambda a, b: a + b, doubled)
# print("Lambda result:", result2)

'''
3. Why reduce Needs a Two-Parameter Function  
Write a Python program that imports `reduce` from `functools` and uses it on `[1, 2, 3, 4, 5]` with a lambda `lambda a, b: a + b` to compute the sum. Then create a second reduce that computes the product using `lambda a, b: a * b`.
'''
# from functools import reduce
# numbers = [1, 2, 3, 4, 5]
# #y Sum of numbers
# total = reduce(lambda a, b: a + b, numbers)
# print("Sum:", total)
# #y Product of numbers
# product = reduce(lambda a, b: a * b, numbers)
# print("Product:", product)

'''
4. Chain the Pipeline into One Expression  
Write a Python program that combines filtering, mapping, and reducing into a single chained expression, e.g.:
```python
result = reduce(lambda a, b: a + b, map(lambda x: x * 2, filter(lambda x: x % 2 == 0, numbers)))
```
Use the list `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` and confirm the result is `60`. Then rewrite the same chained expression with named functions instead of lambdas. 
'''
# from functools import reduce
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# #y Using lambda functions
# result = reduce(
#     lambda a, b: a + b,
#     map(
#         lambda x: x * 2,
#         filter(lambda x: x % 2 == 0, numbers)
#     )
# )
# print("Lambda result:", result)
# #y Using named functions
# def is_even(x):
#     return x % 2 == 0
# def double_it(x):
#     return x * 2
# def add(a, b):
#     return a + b
# result = reduce(add, map(double_it, filter(is_even, numbers)))
# print("Named function result:", result)