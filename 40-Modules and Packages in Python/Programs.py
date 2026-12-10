'''
1. Create a Module and Import It  
Create a Python file named `calc.py` containing two functions: `add(a, b)` returning the sum and `subtract(a, b)` returning the difference. Then create a separate file `main.py` that imports the entire module with `import calc` and calls `calc.add(5, 3)` and `calc.subtract(5, 3)`. Print both results.
'''


'''
2. Selective Imports vs. Wildcard Imports  
Using the same `calc.py` module from Question 1, write a `main.py` that demonstrates three import styles in separate sections: (a) `import calc` and call with the prefix, (b) `from calc import add` and call without a prefix, and (c) `from calc import *` and call both functions directly. 
'''
# #y A. Import entire module
# import calc
# print("A. Entire module:")
# print(calc.add(5, 3))
# print(calc.subtract(5, 3))
# #y B. Import selected function
# from calc import add
# print("\nB. Selective import:")
# print(add(5, 3))
# #y C. Import all functions
# from calc import *
# print("\nC. Wildcard import:")
# print(add(5, 3))
# print(subtract(5, 3))

'''
3. Build a Package with Multiple Modules  
Create a package by making a folder named `calculator/` containing an empty `__init__.py`, plus two modules: `calc.py` (with `add` and `subtract`) and `advanced.py` (with `multiply` and `divide`). From a `main.py` outside the package folder, import both modules using package-qualified imports (e.g., `from calculator import calc, advanced`) and call all four functions. 
'''


'''
4. File Path and Import Visibility  
Using the `calculator/` package from Question 3, write two versions of a test script: one placed inside the package folder that imports `calc` directly (`import calc`), and one placed outside in the project root that must use `from calculator import calc`. Run both and compare. Then move the outside script into a different directory and document what error occurs. 
'''


'''
5. Debug an ImportError  
Consider this scenario: a `main.py` file contains `from calc import add` and calls `add(2, 3)`, but running it produces `ModuleNotFoundError: No module named 'calc'`. Write out the program as described, run it, and document the exact error. Then answer: what are the possible causes (e.g., `calc.py` is in a different folder, the script is run from the wrong directory, or `calc.py` is inside a package that requires a qualified import)? Fix the issue and confirm the program runs. 
'''