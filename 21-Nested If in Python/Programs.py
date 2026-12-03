'''
1. Basic Nested If with Salary Parity  
Write a Python program that assigns a value to a variable `salary`. Use a nested `if` structure where the outer condition checks whether `salary` is even (using the modulus operator). Inside that block, add an inner `if` that checks whether `salary` is greater than 5. If both conditions are true, print "Great job"; if the salary is even but not greater than 5, print "Better luck next time". If the salary is odd, the program should print nothing. Test with values like 8, 4, and 7.
'''
# salary = 8
# if salary % 2 == 0:
#     if salary > 5:
#         print("Great job")
#     else:
#         print("Better luck next time")

'''
2. Trace the Execution Path
Write a Python program with a nested `if` that checks if a number is even and, if so, whether it is positive. Add print statements at each level (e.g., "Outer condition true", "Inner condition true") so the output reveals the execution path. Run the program with inputs: 6, -4, 3, and 0. Then answer: which inputs cause the inner block to be skipped entirely, and why?
'''
# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print("Outer condition true")
#     if num > 0:
#         print("Inner condition true")
#     else:
#         print("Inner condition false")
# else:
#     print("Outer condition false")

'''
3. Nested If vs Combined Boolean Condition
Write two versions of a program that prints "Eligible" only when a number is even AND greater than 10. Version A uses a nested `if` (outer checks even, inner checks > 10). Version B uses a single `if` with a combined condition using `and`. Run both with the same inputs (e.g., 12, 8, 15). 
'''
# num = 12
# if num % 2 == 0:
#     if num > 10:
#         print("Eligible")

# num = 12
# if num % 2 == 0 and num > 10:
#     print("Eligible")

'''
4. Multi-Level Nested If with Thresholds
Write a Python program that takes a `salary` variable and uses nested `if` statements to categorize it: first check if the salary is even; if even, then check if it is greater than 5. If greater than 5, further nest another `if` to check if it is greater than 10, printing "Excellent", otherwise printing "Great job". If even but not greater than 5, print "Better luck next time". If odd, print "Odd salary—skipped". Test with 12, 8, 4, and 7.
'''
# salary = 12
# if salary % 2 == 0:
#     if salary > 5:
#         if salary > 10:
#             print("Excellent")
#         else:
#             print("Great job")
#     else:
#         print("Better luck next time")
# else:
#     print("Odd salary—skipped")

'''
5. Debug a Nested If Logic Bug
The following program is intended to print "Great job" when a salary is even and greater than 5, but it has a logical bug in the indentation/nesting:
```python
salary = 8
if salary % 2 == 0:
    print("Salary is even")
if salary > 5:
    print("Great job")
```
'''
# salary = 8
# if salary % 2 == 0:
#     print("Salary is even")
#     if salary > 5:
#         print("Great job")