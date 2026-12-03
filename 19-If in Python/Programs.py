'''
1. Even or Odd Checker  
Write a Python program that takes a number as input and uses an `if` statement with the modulus operator (`%`) to check whether the number is even. If it is even, print "Even"; otherwise, print nothing.
'''
# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print(f"num is Even")

'''
2. Indentation Practice  
Write a Python program with an `if` statement that prints "Condition is True" when a variable `x` is greater than 10. Ensure the print statement is properly indented inside the `if` block.
'''
# x = int(input("Enter a number: "))
# if x > 10:
#     print("Condition is True")

'''
3. Boolean Condition Evaluation  
Write a Python program that assigns a boolean value (`True` or `False`) to a variable `is_ready`, then uses an `if` statement to print "Ready to go!" only when `is_ready` evaluates to `True`. Run the program twice—once with `True` and once with `False`—and observe the output.
'''
# is_ready = True
# if is_ready:
#     print("Ready to go!")

# is_ready = False
# if is_ready:
#     print("Ready to go!")

'''
4. Modulus Remainder Demonstration  
Write a Python program that takes two numbers, `num` and `divisor`, and uses the modulus operator to compute the remainder. Then use an `if` statement to print "Remainder is zero" when the remainder equals 0, and print "Remainder is not zero" otherwise (you may use a second `if` for now, since `else` hasn't been covered yet).
'''
# num = 10
# divisor = 2
# remainder = num % divisor
# if remainder == 0:
#     print("Remainder is zero")
# if remainder != 0:
#     print("Remainder is not zero")

'''
5. Consistent Indentation Style
Write a Python program containing two separate `if` statements—one using 4 spaces for indentation and another using a tab. Add comments explaining why mixing tabs and spaces can cause problems in Python, and rewrite the program so both blocks use consistent 4-space indentation.
'''
# num = 10
# if num > 5:
#     print("Number is greater than 5") 
# if num < 20:
# 	print("Number is less than 20")