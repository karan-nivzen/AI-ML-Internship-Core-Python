'''
1. Write the Recursive Factorial Function  
Write a Python function `fact(num)` that computes the factorial of a number using recursion, based on the definition `n! = n × (n-1)!`. Include a base case that returns `1` when `num == 1` (or `num <= 1`). Test it with `5` and confirm the output is `120`. 
'''
# def fact(num):
#     if num <= 1:
#         return 1
#     return num * fact(num - 1)
# print(fact(5))

'''
2. Trace the Call Stack Manually  
Using your recursive `fact(num)` function, call it with `num = 4`. Before running, write down the sequence of recursive calls that will be made and the base case that stops the recursion. Then answer: how many frames are on the call stack at the deepest point, and what values does each frame return during the unwinding phase? Verify your trace by setting a breakpoint inside the function and stepping into each call to observe the stack grow and then unwind.
'''
# def fact(num):
#     if num == 1:
#         return 1
#     return num * fact(num - 1)
# print(fact(4))

'''
3. Guard Against Invalid Input  
Extend the recursive factorial function so it handles edge cases: return `1` when `num == 0` (since `0! = 1`), and print a message like "Factorial is not defined for negative numbers" when `num < 0` (returning `None`). Test with `0`, `1`, `5`, and `-3`. 
'''
# def fact(num):
#     if num < 0:
#         print("Factorial is not defined for negative numbers")
#         return None
#     if num == 0 or num == 1:
#         return 1
#     return num * fact(num - 1)
# print(fact(0))
# print(fact(1))
# print(fact(5))
# print(fact(-3))

'''
4. Compare Recursion Depth with Iteration  
Write both an iterative `fact_iter(num)` (using a `for` loop with an accumulator) and a recursive `fact_rec(num)`. Test both with `num = 6` and confirm they both return `720`. Then use `sys.getrecursionlimit()`
'''
# import sys
# #y Iterative factorial
# def fact_iter(num):
#     result = 1
#     for i in range(1, num + 1):
#         result *= i
#     return result
# #y Recursive factorial
# def fact_rec(num):
#     if num <= 1:
#         return 1
#     return num * fact_rec(num - 1)
# print("Iterative:", fact_iter(6))
# print("Recursive:", fact_rec(6))
# print("Recursion limit:", sys.getrecursionlimit())