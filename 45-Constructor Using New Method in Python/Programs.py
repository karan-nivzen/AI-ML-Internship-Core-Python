'''
1. Observe the Order of __new__ and __init__  
Write a Python program that defines a class `Computer` with both a `__new__` method (which prints "Creating object..." and returns `super().__new__(cls)`) and an `__init__` method (which prints "Initializing object..." and sets an attribute). Create one object and document the order in which the messages print. 
'''
# class Computer:
#     def __new__(cls):
#         print("Creating object...")
#         return super().__new__(cls)
#     def __init__(self):
#         print("Initializing object...")
#         self.ram = 16
# comp = Computer()
# print(comp.ram)

'''
2. Override __new__ Without Returning an Instance (The Bug)  
Write a Python program that defines a class `Computer` with an overridden `__new__` method that prints "Custom creation" but does not return an instance. Then create an object and try to access an attribute or method on it. Document the error that occurs (e.g., `NoneType object has no attribute`). 
'''
# class Computer:
#     def __new__(cls):
#         print("Custom creation")
# comp = Computer()
# print(comp.ram)

'''
3. Fix the Overridden __new__  
Take the buggy program from Question 2 and fix it so `__new__` returns a valid instance via `super().__new__(cls)`. Add an `__init__` method that sets an attribute, create an object, and confirm both creation and initialization work. 
'''
# class Computer:
#     def __new__(cls):
#         print("Creating object")
#         return super().__new__(cls)
#     def __init__(self):
#         print("Initializing object")
#         self.ram = 16
# comp = Computer()
# print(comp.ram)

'''
4. Implement a Singleton with __new__  
Write a Python program that uses an overridden `__new__` to implement a singleton pattern—a class that allows only one instance. Use a class variable (e.g., `_instance = None`) and in `__new__`, check if `_instance` exists; if not, create it via `super().__new__(cls)` and store it, then return `_instance`. Create two objects `a = Singleton()` and `b = Singleton()` and confirm that `a is b` (both refer to the same instance). 
'''
# class Singleton:
#     _instance = None
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance = super().__new__(cls)
#         return cls._instance
# a = Singleton()
# b = Singleton()
# print(a is b)

'''
5. Count Objects Using __new__
Write a Python program that defines a class Computer with a class variable count = 0. Override __new__ to increase the count whenever a new object is created. Create three objects and print the total number of objects created.
'''
# class Computer:
#     count = 0
#     def __new__(cls):
#         cls.count += 1
#         return super().__new__(cls)
# comp1 = Computer()
# comp2 = Computer()
# comp3 = Computer()
# print("Total objects:", Computer.count)