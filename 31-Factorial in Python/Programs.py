'''
1. Iterative Factorial Function  
Write a Python function `fact(num)` that computes the factorial of a number using an iterative approach: initialize a result variable to `1`, then use a `for` loop with `range(1, num + 1)` to multiply the result by each integer. Test it with `5`, `0`, and `1`. 
'''
# def fact(num):
#     result = 1
#     for i in range(1, num + 1):
#         result = result * i
#     return result
# print("Factorial of 5:", fact(5))
# print("Factorial of 0:", fact(0))
# print("Factorial of 1:", fact(1))

'''
2. Verify Large Factorials  
Write a Python program that computes and prints the factorial of `20`, `30`, and `50` using your `fact()` function. Compare each result against a trusted external source (or Python's built-in `math.factorial`). 
'''
# import math
# def fact(num):
#     result = 1
#     for i in range(1, num + 1):
#         result = result * i
#     return result
# print("Factorial of 20:", fact(20))
# print("Factorial of 30:", fact(30))
# print("Factorial of 50:", fact(50))
# # Comparing with math.factorial()
# print("\nVerification:")
# print(fact(20) == math.factorial(20))
# print(fact(30) == math.factorial(30))
# print(fact(50) == math.factorial(50))

'''
3. Build the Function Incrementally with pass  
Write a Python program where you first create a stub function `fact(num)` containing only `pass`, call it, and observe that it returns `None`. Then gradually complete the function: add the result initialization, add the loop, add the multiplication, and add the `return` statement—testing after each step. 
'''
# def fact(num):
#     pass
# print(fact(5))
# def fact(num):
#     result = 1
# print(fact(5))
# def fact(num):
#     result = 1
#     for i in range(1, num + 1):
#         pass
# print(fact(5))
# def fact(num):
#     result = 1
#     for i in range(1, num + 1):
#         result = result * i
# print(fact(5))
# def fact(num):
#     result = 1
#     for i in range(1, num + 1):
#         result = result * i
#     return result
# print(fact(5))

'''
4. Trace the Accumulator with a Debugger  
Write the iterative `fact(num)` function and call it with `num = 5`. Describe (in comments) exactly where you would place a breakpoint (inside the loop) and which variables you would watch (`result` and the loop variable). Then answer: what are the successive values of `result` after each iteration, and what is the final returned value? Explain how watching the accumulator step by step confirms that the loop multiplies `1 × 2 × 3 × 4 × 5`.
'''
# def fact(num):
#     result = 1
#     for i in range(1, num + 1):
#         # Place breakpoint here
#         # Watch variables: result and i
#         result = result * i
#     return result
# print("Factorial:", fact(5))

'''
5. From Iteration to Recursion (Preview)  
Write the iterative factorial function and test it with `num = 6`. Then, based on the video's note that factorial directly mirrors its recursive definition (`n! = n × (n-1)!`, with `0! = 1`), write a recursive version `fact_rec(num)` with a base case and a recursive call. Test both versions with `0` through `6` and confirm they produce identical results. 
'''
# #y Iterative Factorial
# def fact(num):
#     result = 1
#     for i in range(1, num + 1):
#         result = result * i
#     return result
# #y Recursive Factorial
# def fact_rec(num):
#     if num == 0:
#         return 1
#     return num * fact_rec(num - 1)
# #y Testing both functions
# for i in range(7):
#     print(i, fact(i), fact_rec(i))