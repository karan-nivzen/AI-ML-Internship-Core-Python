'''
1. Number Name Printer with match-case
Write a Python program that takes a number (1–5) and uses a `match` statement with `case` blocks to print its written form (e.g., 1 → "One", 2 → "Two"). Include a `case _` block that prints "Incorrect input" for any other value. Compare this to an earlier `if-elif-else` version.
'''
# number = int(input("Enter a number (1-5): "))
# match number:
#     case 1:
#         print("One")
#     case 2:
#         print("Two")
#     case 3:
#         print("Three")
#     case 4:
#         print("Four")
#     case 5:
#         print("Five")
#     case _:
#         print("Incorrect input")

'''
2. match-case vs. if-elif-else Refactor
Rewrite the following `if-elif-else` chain using a `match` statement:
```python
command = "start"
if command == "start":
    print("Starting...")
elif command == "stop":
    print("Stopping...")
elif command == "pause":
    print("Pausing...")
else:
    print("Unknown command")
```
Run both versions with commands "start", "pause", and "restart". 
'''
#y Using if-elif-else
# command = "start"
# if command == "start":
#     print("Starting...")
# elif command == "stop":
#     print("Stopping...")
# elif command == "pause":
#     print("Pausing...")
# else:
#     print("Unknown command")
#y Using match-case
# command = "pause"
# match command:
#     case "start":
#         print("Starting...")
#     case "stop":
#         print("Stopping...")
#     case "pause":
#         print("Pausing...")
#     case _:
#         print("Unknown command")

'''
3. Demonstrate the case _ Catch-All
Write a Python program that uses a `match` statement to categorize a number: `case 1` prints "One", `case 2` prints "Two", and `case _` prints "Other number". Test with 1, 2, and 42. Then answer: what happens if you remove the `case _` block and match a value like 42? Explain how this differs from a traditional `switch` statement without a `default` case, and why Python's explicit wildcard is useful.
'''
# number = int(input("Enter a number: "))
# match number:
#     case 1:
#         print("One")
#     case 2:
#         print("Two")
#     case _:
#         print("Other number")

'''
4. When to Use match vs. if-else
Write two programs that both classify a `score` variable:
   - **Program A** uses a `match` statement with discrete cases like `case 100`, `case 90`, `case 80`.
   - **Program B** uses an `if-elif-else` chain with range conditions like `if score >= 90`, `elif score >= 80`, etc.
Run both with scores 100, 85, and 72.
'''
#y Program A: Using match-case for discrete values
# score = 100
# match score:
#     case 100:
#         print("Excellent")
#     case 90:
#         print("Very Good")
#     case 80:
#         print("Good")
#     case _:
#         print("Other score")
#y Program B: Using if-elif-else for range conditions
# score = 85
# if score >= 90:
#     print("Very Good")
# elif score >= 80:
#     print("Good")
# elif score >= 70:
#     print("Average")
# else:
#     print("Needs Improvement")

'''
5. Debug a match-case Fallback Scenario
Write a Python program that uses a `match` statement to print a day type based on a `day` variable: `case "Saturday"` and `case "Sunday"` print "Weekend", and `case _` prints "Weekday". Then intentionally test with a value like `"Funday"`. Explain, using debugging concepts from earlier lessons, how you would set a breakpoint on the `match` line, inspect the `day` variable, and step through to observe that control falls into `case _`. Also explain why no fall-through bug can occur here, unlike classic C switch-case without `break`.
'''
# day = "Funday"
# match day:
#     case "Saturday":
#         print("Weekend")
#     case "Sunday":
#         print("Weekend")
#     case _:
#         print("Weekday")