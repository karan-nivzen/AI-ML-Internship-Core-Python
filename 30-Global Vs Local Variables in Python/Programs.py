'''
1. Access a Global Variable Inside a Function  
Write a Python program that defines a global variable `A = 10` outside any function. Create a function `show_global()` that prints the value of `A` without assigning to it. Call the function and also print `A` outside the function. 
'''
# A = 10
# def show_global():
#     print("Inside Function:", A)
# show_global()
# print("Outside Function:", A)

'''
2. Demonstrate Local Shadowing  
Write a Python program with a global variable `A = 10`. Create a function `change_local()` that assigns `A = 15` inside the function and prints it. After calling the function, print `A` in the global scope. Answer: why does the global `A` remain `10`? Then modify the function to attempt `print(A)` after the local assignment.
'''
# A = 10
# def change_local():
#     A = 15
#     print("Inside Function:", A)
# change_local()
# print("Outside Function:", A)
# #y print A after local assignment
# A = 10
# def change_local():
#     A = 15
#     print("Local A:", A)
# change_local()
# print("Global A:", A)

'''
3. Modify a Global Variable via globals()  
Write a Python program with a global variable `A = 10`. Create a function `modify_global()` that changes the global value using `globals()['A'] = 20`. Call the function, then print `A` outside to confirm it is now `20`. l namespace.
'''
# A = 10
# def modify_global():
#     globals()['A'] = 20
# modify_global()
# print("Updated A:", A)

'''
4. Inspect the Global Scope Dictionary  
Write a Python program that defines several global variables (e.g., `A = 10`, `name = "Alice"`, `flag = True`). Then create a function `inspect_globals()` that prints `globals()` and iterates over its `.items()`, printing each variable name and value—but filter so only keys not starting with `"__"` are shown (to hide Python's built-in entries).
'''
# A = 10
# name = "Alice"
# flag = True
# def inspect_globals():
#     print("Global Dictionary:")
#     for key, value in globals().items():
#         if not key.startswith("__"):
#             print(key, ":", value)
# inspect_globals()

'''
5. Scope Error and the Private/Public Analogy  
Write a Python program with a function `make_local()` that creates a local variable `secret = "hidden"` and prints it inside the function. Then, outside the function, attempt to print `secret`. Run the program and document the `NameError`.
'''
# def make_local():
#     secret = "hidden"
#     print("Inside Function:", secret)
# make_local()
# print("Outside Function:", secret)