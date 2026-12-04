'''
1. Skip Numbers Divisible by Three with continue  
Write a Python program using a `for` loop with `range(1, 11)` that prints all numbers except those divisible by 3. Implement it twice: Version A uses an `if` condition to print only when `num % 3 != 0`; Version B uses `continue` to skip the rest of the iteration when `num % 3 == 0`. Run both and confirm they produce identical output.
'''
#y Version A: Using if condition
# for num in range(1, 11):
#     if num % 3 != 0:
#         print(num)

#y Version B: Using continue
# for num in range(1, 11):
#     if num % 3 == 0:
#         continue
#     print(num)

'''
2. Early Exit with break  
Write a Python program that loops through numbers 1 to 10 using a `for` loop, printing each number, but uses `break` to exit the loop immediately once the value 5 is reached. After the loop, print "Loop ended". Then answer: what numbers are printed, and does the code after the loop still execute? Explain how this differs from what `continue` would do at the same point.
'''
# for i in range(1, 11):
#     if i == 5:
#         break
#     print(i)
# print("Loop ended")

'''
3. continue vs. break Side-by-Side  
Write a program with two separate loops that make the difference between `continue` and `break` explicit:
- Loop 1 iterates 1–6 and uses `continue` when the number equals 4, printing all other numbers.
- Loop 2 iterates 1–6 and uses `break` when the number equals 4, printing numbers before the break.
Run the program and document the outputs. 
'''
#y Loop 1: Using continue
# for i in range(1, 7):
#     if i == 4:
#         continue
#     print(i)
#y Loop 2: Using break
# for i in range(1, 7):
#     if i == 4:
#         break
#     print(i)

'''
4. Filter with continue in a Data Loop  
Write a Python program that iterates over the list `[12, 7, 9, 20, 15, 4, 30]` and prints only numbers that are not divisible by 3, using `continue` to skip the divisible-by-3 values. Then modify the program so it also skips numbers greater than 20 using a second `continue`.
'''
# numbers = [12, 7, 9, 20, 15, 4, 30]
# for num in numbers:
#     if num % 3 == 0:
#         continue
#     print(num)