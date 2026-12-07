'''
1. Default Arguments for Optional Parameters  
Write a Python function `greet(name, greeting="Hello")` that prints a greeting using the provided `name` and the `greeting` parameter. Call it once with only a name and once with both a name and a custom greeting. 
'''
# def greet(name, greeting="Hello"):
#     print(greeting, name)
# greet("Alice")
# greet("John", "Good Morning")

'''
2. Variable-Length Positional Arguments with *args  
Write a Python function `add_all(*numbers)` that accepts any number of positional arguments and returns their sum. Call it with 2, 4, and 6 arguments. Then add a line inside the function that prints `type(numbers)` and the tuple contents.
'''
# def add_all(*numbers):
#     print("Type:", type(numbers))
#     print("Numbers:", numbers)
#     return sum(numbers)
# print("Sum:", add_all(10, 20))
# print("Sum:", add_all(10, 20, 30, 40))
# print("Sum:", add_all(10, 20, 30, 40, 50, 60))

'''
3. Keyword Arguments to Avoid Order Confusion  
Write a function `describe_pet(animal, name, age)` that prints a sentence like "The dog named Rex is 3 years old." Call it once using positional arguments and once using keyword arguments (explicitly naming each parameter, possibly in a different order). Then deliberately call the positional version with swapped values (e.g., name in the animal slot) and document the confusing output. 
'''
# def describe_pet(animal, name, age):
#     print("The", animal, "named", name, "is", age, "years old.")
# #y Positional arguments
# describe_pet("dog", "Rex", 3)
# #y Keyword arguments
# describe_pet(name="Tommy", age=2, animal="cat")
# #y Swapped positional arguments
# describe_pet("Rex", "dog", 3)

'''
4. Keyword Variable-Length Arguments with kwargs  
Write a Python function `order_pizza(size, toppings)` that prints the pizza size and then iterates over the extra keyword arguments using `.items()` to list each topping. Call it with `order_pizza("large", cheese=True, olives=True, pepperoni=True)` and with only `order_pizza("small")`. 
'''
# def order_pizza(size, **toppings):
#     print("Pizza Size:", size)
#     for key, value in toppings.items():
#         print(key, ":", value)
# order_pizza("large", cheese=True, olives=True, pepperoni=True)
# print()
# order_pizza("small")

'''
5. Distinguish *args from kwargs and Debug an Ordering Bug  
Write a single function `show_args(*args, kwargs)` that prints the tuple of positional arguments and the dictionary of keyword arguments separately. Call it with a mix such as `show_args(1, 2, 3, color="red", size=10)`. Then consider this buggy call to `describe_pet(animal, name, age)`:
```python
describe_pet("Rex", "dog", 3)
```
Predict the incorrect output, explain how it stems from argument-order confusion, and describe how you would use an IDE debugger (breakpoint on the function's first line, watching each parameter) to confirm that `animal` received `"Rex"` and `name` received `"dog"`.
'''
# def show_args(*args, **kwargs):
#     print("Positional Arguments:", args)
#     print("Keyword Arguments:", kwargs)
# show_args(1, 2, 3, color="red", size=10)
# #y Argument Ordering Bug
# def describe_pet(animal, name, age):
#     print("The", animal, "named", name, "is", age, "years old.")
# describe_pet("Rex", "dog", 3)
# #y Correct call
# describe_pet("dog", "Rex", 3)