'''
1. While Loop vs. For Loop Over a List  
Write two versions of a program that prints each element of the list `fruits = ["apple", "banana", "cherry", "date"]`:
- Version A uses a `while` loop with a manual index variable (`i = 0`, condition `i < len(fruits)`, increment `i += 1`).
- Version B uses a `for` loop to iterate directly over the list.
Run both and compare the number of lines.
'''
# fruits = ["apple", "banana", "cherry", "date"]
# # Version A: Using while loop
# i = 0
# while i < len(fruits):
#     print(fruits[i])
#     i += 1
# # Version B: Using for loop
# for fruit in fruits:
#     print(fruit)

'''
2. Iterate Over a Numeric Range with range()  
Write a Python program that uses a `for` loop with `range()` to print the numbers 1 through 10. Then modify it to print only even numbers from 1 to 20. Finally, rewrite the same even-number program using a `while` loop with a counter.
'''
#y A. Print numbers 1 to 10
# for i in range(1, 11):
#     print(i)

#y B. Print even numbers from 1 to 20
# for i in range(2, 21, 2):
#     print(i)

#y C. Same even-number program using while loop
# i = 2
# while i <= 20:
#     print(i)
#     i += 2

'''
3. Handle Dynamic Data Length  
Write a program that takes a list of numbers—first test with a short list `[10, 20, 30]`, then with a longer list `[5, 15, 25, 35, 45]`—and uses a `for` loop to print each number and its square.
'''
# # Test 1: Short list
# numbers = [10, 20, 30]
# for num in numbers:
#     print(num, "Square =", num ** 2)
# # Test 2: Longer list
# numbers = [5, 15, 25, 35, 45]
# for num in numbers:
#     print(num, "Square =", num ** 2)

'''
4. For Loop Over Different Iterable Types  
Write a Python program that uses `for` loops to iterate over four different iterable types: a list (`[1, 2, 3]`), a tuple (`("a", "b", "c")`), a string (`"hello"`), and a dictionary (`{"name": "Alice", "age": 25}`). For the dictionary, iterate over its keys using `.keys()` and its values using `.values()`.
'''
# 1. Iterate over a list
# my_list = [1, 2, 3]
# for item in my_list:
#     print(item)
# # 2. Iterate over a tuple
# my_tuple = ("a", "b", "c")
# for item in my_tuple:
#     print(item)
# # 3. Iterate over a string
# my_string = "hello"
# for item in my_string:
#     print(item)
# # 4. Iterate over dictionary keys
# my_dict = {"name": "Alice", "age": 25}
# for key in my_dict.keys():
#     print(key)
# # 5. Iterate over dictionary values
# for value in my_dict.values():
#     print(value)

'''
5. When to Use while Instead of for  
Write a Python program that simulates waiting for a specific state: start with a variable `status = "loading"`, and use a `while` loop that keeps printing "Waiting..." and changes the status to `"ready"` after 3 iterations (use a counter). Print "Done!" when the loop exits. Then answer: why is a `while` loop more appropriate here than a `for` loop, given that the iteration depends on a condition (status) rather than a collection? Describe how you would debug this program by setting a breakpoint inside the loop and watching the counter and `status` variables change.
'''
# status = "loading"
# count = 0
# while status == "loading":
#     print("Waiting...")
#     count += 1
#     if count == 3:
#         status = "ready"
# print("Done!")
