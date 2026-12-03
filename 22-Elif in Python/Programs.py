'''
1. Number Name Printer: if vs. elif
Write two versions of a program that prints the written form of numbers 1 through 5 (e.g., 1 → "One", 2 → "Two"). Version A uses five separate `if` statements. Version B uses a single `if` with `elif` clauses. Test both with inputs 3 and 7. Explain in comments why Version A may print multiple outputs or none, while Version B prints exactly one output or nothing.
'''
#y Version A: Using five separate if statements
# num = int(input("Enter a number: "))
# if num == 1:
#     print("One")
# if num == 2:
#     print("Two")
# if num == 3:
#     print("Three")
# if num == 4:
#     print("Four")
# if num == 5:
#     print("Five")

#y Version B: Using if-elif
# num = int(input("Enter a number: "))
# if num == 1:
#     print("One")
# elif num == 2:
#     print("Two")
# elif num == 3:
#     print("Three")
# elif num == 4:
#     print("Four")
# elif num == 5:
#     print("Five")

'''
2. Add a Final else for Out-of-Range Inputs
Extend the `elif` version of the number-name program so it includes a final `else` clause that prints "Incorrect input" for any number outside 1–5. Test with 0, 5, and 9. Then explain, using the syntax rule from the video, why the `else` must appear only once and only at the end of the chain.
'''
# num = int(input("Enter a number (1-5): "))
# if num == 1:
#     print("One")
# elif num == 2:
#     print("Two")
# elif num == 3:
#     print("Three")
# elif num == 4:
#     print("Four")
# elif num == 5:
#     print("Five")
# else:
#     print("Incorrect input")

'''
3. Trace elif Execution with Step-By-Step Output
Write a program using `if-elif-else` that checks a number and prints different messages for 1, 2, 3, and a default case. Add print statements inside each branch (e.g., "Checking condition 1...") so the output reveals the sequential evaluation. Run it with input 2 and with input 4. Then answer: after the matching condition executes, does Python check the remaining `elif` conditions? How would a debugger's step-over feature confirm this?
'''
# num = int(input("Enter a number: "))
# if num == 1:
#     print("Checking condition 1...")
#     print("One")
# elif num == 2:
#     print("Checking condition 2...")
#     print("Two")
# elif num == 3:
#     print("Checking condition 3...")
#     print("Three")
# else:
#     print("Checking default condition...")
#     print("Number not found")

'''
4. Nested if-elif-else with Number and Salary
Write a Python program that takes a number (1–5) and a `salary` variable. First use an `if-elif-else` chain to print the number's written form. Then, nested inside the branch for number 3, add a nested `if-else` that checks whether `salary` is even and prints "Great job" or "Better luck next time". Test with (number=3, salary=8), (number=3, salary=5), and (number=2, salary=8). Explain how nesting extends the elif chain to handle multi-variable decisions.
'''
# num = int(input("Enter a number (1-5): "))
# salary = int(input("Enter salary: "))
# if num == 1:
#     print("One")
# elif num == 2:
#     print("Two")
# elif num == 3:
#     print("Three")
#     if salary % 2 == 0:
#         print("Great job")
#     else:
#         print("Better luck next time")
# elif num == 4:
#     print("Four")
# elif num == 5:
#     print("Five")
# else:
#     print("Incorrect input")

'''
5. Refactor Multiple ifs into an elif Chain
The following program checks a grade and prints a remark, but it uses independent `if` statements, causing incorrect multiple outputs:
```python
score = 85
if score >= 90:
    print("Excellent")
if score >= 80:
    print("Good")
if score >= 70:
    print("Average")
else:
    print("Needs improvement")
```
Rewrite the program using a proper `if-elif-else` chain so only the first matching condition executes (e.g., 85 should print only "Good"). Then explain, using the debugger trace concept from the video, how the original version evaluates all three `if` conditions and why the `elif` version short-circuits after the first true condition. Test with 95, 85, 75, and 60.
'''
# score = int(input("Enter your score: "))
# if score >= 90:
#     print("Excellent")
# elif score >= 80:
#     print("Good")
# elif score >= 70:
#     print("Average")
# else:
#     print("Needs improvement")