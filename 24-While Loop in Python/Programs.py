'''
1. Controlled While Loop with Counter  
Write a Python program using a `while` loop that prints "Hello World" exactly five times. Use a counter variable `i` that is initialized before the loop, checked in the loop condition (`i <= 5`), and incremented inside the loop. After the loop ends, print the final value of `i`.
'''
# i = 1
# while i <= 5:
#     print("Hello World")
#     i += 1
# print("Final value of i:", i)

'''
2. Fix the Infinite Loop  
The following program is intended to print numbers 1 through 5, but it runs forever:
```python
i = 1
while i <= 5:
    print(i)
```
Identify the missing step, fix the program, Then describe how you would use a debugger's step-over feature to observe that `i` never changes and confirm the cause of the infinite loop.
'''
# i = 1
# while i <= 5:
#     print(i)
#     i += 1

'''
3. Nested While Loops with print(end=...)  
Write a Python program with an outer `while` loop that runs 3 times and prints "Day" followed by a newline. Inside it, add an inner `while` loop that runs 4 times and prints "Hour" on the same line using `print("Hour", end=" ")`. After the inner loop, print a blank line to separate days. Run the program.
'''
# i = 1
# while i <= 3:
#     print("Day", i)
#     j = 1
#     while j <= 4:
#         print("Hour", end=" ")
#         j += 1
#     print()
#     i += 1

'''
4. Reset the Inner Loop Counter  
Write a nested `while` loop program where the outer loop runs 3 times (printing "Outer") and the inner loop runs 2 times (printing "Inner"). Intentionally place the inner counter initialization (`j = 1`) outside the outer loop, run the program, and observe the incorrect output. Then fix the bug by moving `j = 1` inside the outer loop.
'''
#y A. Incorrect program (j initialized outside the outer loop)
# i = 1
# j = 1
# while i <= 3:
#     print("Outer")
#     while j <= 2:
#         print("Inner")
#         j += 1
#     i += 1

#y B. Correct program (j initialized inside the outer loop)
# i = 1
# while i <= 3:
#     print("Outer")
#     j = 1
#     while j <= 2:
#         print("Inner")
#         j += 1
#     i += 1

'''
5. Trace Loop Execution with Variable Inspection  
Write a Python program with a nested `while` loop: the outer loop uses counter `i` from 1 to 2, and the inner loop uses counter `j` from 1 to 3, printing `(i, j)` pairs. Then answer: how many total lines are printed, and what are the final values of `i` and `j` after both loops complete? Describe where you would place a breakpoint and which variables you would watch to verify that `j` resets to 1 at the start of each outer iteration and that `i` reaches 3 (not 2) when the outer condition finally fails.
'''
# i = 1
# while i <= 2:
#     j = 1
#     while j <= 3:
#         print(i, j)
#         j += 1
#     i += 1
