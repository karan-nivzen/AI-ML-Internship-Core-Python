'''
1. Class vs. Instance: The Parentheses Matter  
Write a Python program that defines a class `Computer` with a method `describe(self)` that prints "I am a computer." First, assign the class itself to a variable without parentheses: `comp_ref = Computer`. Then create a real object with parentheses: `comp_obj = Computer()`. Try calling `describe()` on both and document the results (one will fail). 
'''
# class Computer:
#     def describe(self):
#         print("I am a computer.")
# comp_ref = Computer
# comp_obj = Computer()
# comp_obj.describe()
# comp_ref.describe()

'''
2. The Role of self in Instance Methods  
Write a Python program with a class `Remote` that has an attribute `label` set in `__init__`, and a method `show_label(self)` that prints `self.label`. Create two objects: `remote1 = Remote("Living Room")` and `remote2 = Remote("Bedroom")`, and call `show_label()` on each. Then rewrite one call using the class name explicitly: `Remote.show_label(remote1)`. 
'''
# class Remote:
#     def __init__(self, label):
#         self.label = label
#     def show_label(self):
#         print(self.label)
# remote1 = Remote("Living Room")
# remote2 = Remote("Bedroom")
# remote1.show_label()
# remote2.show_label()
# Remote.show_label(remote1)

'''
3. Python's Unified Object Model  
Write a Python program that demonstrates that built-in types are also classes. Use `type(5)` to show that an integer is an instance of the `int` class, and `type("hello")` for the `str` class. Then create a variable `num = 5` and call a method on it, e.g., `num.bit_length()`—confirming that even primitive values have methods. 
'''
# print(type(5))
# print(type("hello"))
# num = 5
# print(num.bit_length())

'''
4. Multiple Independent Objects with Their Own State  
Write a Python program that defines a class `Laptop` with attributes `brand` and `ram` set in `__init__`, and a method `upgrade_ram(amount)` that increases the RAM by the given amount. Create two laptops with different brands and RAM sizes, upgrade only one of them, and print both states. Then answer: why does upgrading one laptop not affect the other? 
'''
# class Laptop:
#     def __init__(self, brand, ram):
#         self.brand = brand
#         self.ram = ram
#     def upgrade_ram(self, amount):
#         self.ram += amount
# laptop1 = Laptop("Dell", 8)
# laptop2 = Laptop("HP", 16)
# laptop1.upgrade_ram(8)
# print(laptop1.brand, laptop1.ram, "GB")
# print(laptop2.brand, laptop2.ram, "GB")

'''
5. Create a class Mobile with two attributes: brand and price. Set these attributes using __init__(). Create two objects with different brands and prices. Display their details and update the price of only one mobile.
'''
# class Mobile:
#     def __init__(self, brand, price):
#         self.brand = brand
#         self.price = price
#     def show_details(self):
#         print(self.brand, self.price)
# mobile1 = Mobile("Samsung", 20000)
# mobile2 = Mobile("Apple", 50000)
# mobile1.price = 25000
# mobile1.show_details()
# mobile2.show_details()