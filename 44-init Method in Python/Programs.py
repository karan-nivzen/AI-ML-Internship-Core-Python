'''
1. Dynamic Initialization with __init__  
Write a Python program that defines a class `Computer` with an `__init__` method accepting parameters `cpu`, `ram`, and `storage`, and assigns them as instance variables (`self.cpu`, `self.ram`, `self.storage`). Create two objects with different configurations, e.g., `Computer("i7", 16, 512)` and `Computer("i5", 8, 256)`, and print each object's attributes. 
'''
# class Computer:
#     def __init__(self, cpu, ram, storage):
#         self.cpu = cpu
#         self.ram = ram
#         self.storage = storage
# comp1 = Computer("i7", 16, 512)
# comp2 = Computer("i5", 8, 256)
# print(comp1.cpu, comp1.ram, comp1.storage)
# print(comp2.cpu, comp2.ram, comp2.storage)

'''
2. Class Variable vs. Instance Variable  
Write a Python program with a class `Computer` that defines a class variable `brand = "TechCorp"` (shared by all instances) and an `__init__` method that sets instance variables `self.ram` and `self.cpu` (unique per object). Create two objects with different RAM/CPU values, print `brand` from both objects, and then modify `brand` at the class level (`Computer.brand = "NewCorp"`) and print again to observe that both objects see the change. Also print each object's `ram` to confirm instance variables remain independent. 
'''
# class Computer:
#     brand = "TechCorp"
#     def __init__(self, ram, cpu):
#         self.ram = ram
#         self.cpu = cpu
# comp1 = Computer(16, "i7")
# comp2 = Computer(8, "i5")
# print(comp1.brand)
# print(comp2.brand)
# Computer.brand = "NewCorp"
# print(comp1.brand)
# print(comp2.brand)
# print(comp1.ram)
# print(comp2.ram)

'''
3. Automatically Invoked Initializer  
Write a Python program that defines a class `Computer` with an `__init__` method that prints "Initializing a new computer..." and sets `self.ram`. Create two objects and observe that the "Initializing..." message prints twice—once per instantiation—without any explicit call to `__init__`. Then answer: why does the message appear automatically? 
'''
# class Computer:
#     def __init__(self, ram):
#         print("Initializing a new computer...")
#         self.ram = ram
# comp1 = Computer(16)
# comp2 = Computer(8)

'''
4. Clarify __init__ vs. Constructor  
Write a Python program that demonstrates `__init__` is an initializer rather than a constructor. Define a class `Computer` with an `__init__` method, and also define a `__new__` method (the actual constructor) that prints "Allocating object..." before returning the instance. Create an object and observe that `__new__` prints first, then `__init__` prints second. 
'''
# class Computer:
#     def __new__(cls):
#         print("Allocating object...")
#         return super().__new__(cls)
#     def __init__(self):
#         print("Initializing object...")
# comp1 = Computer()

'''
5. Write a Python program that defines a class Computer with an __init__() method accepting brand and ram. Set a default value of 8 for RAM. Create two objects: one with both arguments and another with only the brand. Print the attributes of both objects.
'''
# class Computer:
#     def __init__(self, brand, ram=8):
#         self.brand = brand
#         self.ram = ram
# comp1 = Computer("Dell", 16)
# comp2 = Computer("HP")
# print(comp1.brand, comp1.ram)
# print(comp2.brand, comp2.ram)