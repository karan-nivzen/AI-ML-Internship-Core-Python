'''
1. Optimize Even-Odd Check with if-else
Write a Python program that takes a number as input and checks whether it is even or odd. First implement it using two separate `if` statements, then rewrite it using an `if-else` structure.
'''
#y Using two seprate 'if'
# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print("Even")
# if num % 2 != 0:
#     print("Odd")
#y Using an 'if-else'
# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

'''
2. Debug the Logical Bug
The following code is intended to print "Even" for even numbers and "Odd" for odd numbers, but it contains a logical bug. Identify and fix the bug using debugging techniques:
```python
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
if num % 2 == 1:
    print("Odd")
```
'''
# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

'''
3. Syntax Error vs Logical Error Identifier  
Write two short Python programs: one that contains a syntax error (e.g., a missing colon after an `if` statement) and one that contains a logical error (e.g., using `=` instead of `==` in a condition, or an incorrect modulus check). Run both and document how the IDE responds differently—one should be flagged immediately, while the other runs but produces wrong output.
'''
# num = 10
# if num > 5
#     print("Greater than 5")

# num = 10
# if num % 2 == 1:
#     print("Even")
# else:
#     print("Odd")

'''
4. Breakpoint and Step-Over Simulation 
Write a Python program that takes a number and uses an `if-else` to print "Even" or "Odd". Then, describe exactly where you would place a breakpoint, which variables you would inspect at that breakpoint, and how you would use step-over to trace the execution line by line. Include a scenario where the input causes unexpected output and explain how stepping through would reveal the cause.
'''
# num = int(input("Enter a number: "))
# # Set breakpoint here.
# # Inspect the value of num.
# if num % 2 == 0:
#     # Use Step Over (F10).
#     # Check the remainder: num % 2
#     print("Even")
# else:
#     print("Odd")

'''
5. Debugging with Variable Inspection  
Write a Python program that checks evenness for a list of numbers: `[4, 7, -2, 0, 9]`. The program should print each number along with "Even" or "Odd". Intentionally introduce a subtle bug (e.g., using `num % 2 == 1` which fails for negative odd numbers like `-3`). Then explain how you would use your IDE's debugger—setting a breakpoint inside the loop and watching the `num` and remainder variables—to identify why `-2` or other values behave incorrectly, and fix the condition.
'''
# numbers = [4, 7, -2, 0, 9]
# for num in numbers:
#     remainder = num % 2
#     if remainder == 1:
#         print(num, "Odd")
#     else:
#         print(num, "Even")

# numbers = [4, 7, -2, -3, 0, 9]
# for num in numbers:
#     remainder = num % 2
#     if remainder == -1:  # Incorrect condition
#         print(num, "Odd")
#     else:
#         print(num, "Even")

# numbers = [4, 7, -2, -3, 0, 9]
# for num in numbers:
#     remainder = num % 2
#     if remainder != 0:
#         print(num, "Odd")
#     else:
#         print(num, "Even")