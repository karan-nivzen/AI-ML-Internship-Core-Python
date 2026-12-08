'''
1. Basic Recursion with a Global Counter  
Write a Python program with a recursive function `greet()` that prints "hello" and then calls itself. Use a global counter (declared with the `global` keyword) to track how many times `greet()` has been called, and stop recursion when the counter reaches 5 using an `if` condition. 
'''
# count = 0
# def greet():
#     global count
#     if count == 5:
#         return
#     count += 1
#     print("hello")
#     greet()
# greet()

'''
2. Inspect and Adjust the Recursion Limit  
Write a Python program that imports the `sys` module, prints `sys.getrecursionlimit()` (the default, typically 1000), then raises the limit to `5000` using `sys.setrecursionlimit(5000)` and prints it again. Write a recursive function `countdown(n)` that prints `n` and calls itself with `n - 1` until `n == 0`. Call it with `1500` to prove recursion now works beyond the default limit. 
'''
# import sys
# print("Default recursion limit:", sys.getrecursionlimit())
# sys.setrecursionlimit(5000)
# print("New recursion limit:", sys.getrecursionlimit())
# def countdown(n):
#     if n == 0:
#         print(n)
#         return
#     print(n)
#     countdown(n - 1)
# countdown(1500)

'''
3. Visualize Recursion with time.sleep()  
Write a recursive function `countdown(n)` that prints `n`, pauses briefly using `time.sleep(0.5)`, and calls itself with `n - 1` until `n == 0`. Call it with `n = 5`. 
'''
# import time
# def countdown(n):
#     if n == 0:
#         print(n)
#         return
#     print(n)
#     time.sleep(0.5)
#     countdown(n - 1)
# countdown(5)

'''
4. Catch the Recursion Error  
Write a Python program with a recursive function `infinite(n)` that increments `n` and calls itself without any base case. Run it and document the `RecursionError` that occurs. Then wrap the call in a `try-except` block to catch `RecursionError` and print a friendly message like "Recursion limit reached safely." 
'''
# def infinite(n):
#     n += 1
#     infinite(n)
# try:
#     infinite(1)
# except RecursionError:
#     print("Recursion limit reached safely.")

'''
5. Global vs. Local State in Recursion  
Write a Python program with a recursive function `sum_down(n)` that returns the sum of all integers from `n` down to 1. Implement it without any global variables—carry the accumulation through the return values (e.g., `return n + sum_down(n - 1)` with a base case at `n == 0`). Then write a second version that uses a global accumulator variable modified with the `global` keyword. Test both with `n = 5` and confirm they produce `15`. 
'''
# #y First version: Without global variable
# def sum_down(n):
#     if n == 0:
#         return 0
#     return n + sum_down(n - 1)
# print("Without global:", sum_down(5))
# #y Second version: With global variable
# total = 0
# def sum_global(n):
#     global total
#     if n == 0:
#         return
#     total += n
#     sum_global(n - 1)
# sum_global(5)
# print("With global:", total)