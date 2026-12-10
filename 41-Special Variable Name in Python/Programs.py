'''
1. Observe __name__ in Direct Execution vs. Import  
Create a file `calc.py` that contains `print(__name__)` at the top level. Run `calc.py` directly and document the output (it should print `__main__`). Then create a file `demo.py` that does `import calc`, and run `demo.py`, documenting the output (it should print `calc`). 
'''


'''
2. Demonstrate the Import Side-Effect Problem  
Create a module `calc.py` containing `add(a, b)` and `subtract(a, b)` functions, plus top-level code that calls and prints `add(5, 3)` and `subtract(5, 3)` immediately. Then create `demo.py` that imports `calc` and calls `calc.add(10, 20)`. Run `demo.py` and observe that the test prints from `calc.py` appear unexpectedly before your own output.
'''


'''
3. Fix the Side Effect with if __name__ == "__main__"  
Take the `calc.py` from Question 2 and wrap the test calls (`add(5, 3)` and `subtract(5, 3)`) inside an `if __name__ == "__main__":` block. Now run `calc.py` directly and confirm the tests still print, then run `demo.py` and confirm the tests no longer print—only the imported function call output appears. 
'''


'''
4. Balance Testing and Importing in a Utility Module  
Create a module `math_utils.py` with three functions: `square(n)`, `cube(n)`, and `is_even(n)`. Inside an `if __name__ == "__main__":` block, write a small test suite that prints results for sample inputs (e.g., `square(4)`, `cube(3)`, `is_even(7)`). Run the file directly to see your tests, then create `app.py` that imports and uses `square` and `is_even` without triggering the test suite. 
'''


'''
5. Create a module calculator.py containing add() and multiply() functions. Add test code inside the if __name__ == "__main__": block. Create another file app.py that imports the functions and uses them without running the tests. 
'''