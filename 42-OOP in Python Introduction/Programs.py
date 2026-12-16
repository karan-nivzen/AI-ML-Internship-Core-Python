'''
1. Class as a Blueprint: Define Your First Class  
Write a Python program that defines a class `Phone` as a blueprint. The class should have a method `describe()` that prints a message about the phone. Create two separate objects (instances) from the `Phone` class, e.g., `phone1 = Phone()` and `phone2 = Phone()`, and call `describe()` on each. 
'''
# class Phone:
#     def describe(self):
#         print("This is a mobile phone")
# phone1 = Phone()
# phone2 = Phone()
# phone1.describe()
# phone2.describe()

'''
2. Combine State and Behavior in One Object  
Write a Python program that defines a class `Employee` with two attributes (set inside an `__init__` method): `name` and `salary`. Add two methods: `work()` that prints `"{name} is working"` and `take_break()` that prints `"{name} is taking a break"`. Create an employee object, set its state (name and salary), and call both behaviors. 
'''
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#     def work(self):
#         print(self.name, "is working")
#     def take_break(self):
#         print(self.name, "is taking a break")
# emp1 = Employee("Rahul", 25000)
# emp1.work()
# emp1.take_break()

'''
3. Properties via Variables, Behaviors via Methods  
Write a Python program with a class `Remote` that has an attribute `channel = 1` and two methods: `increase_channel()` (increments the channel) and `show_channel()` (prints the current channel). Create two separate `Remote` objects and call `increase_channel()` on only one of them. Then call `show_channel()` on both and compare. 
'''
# class Remote:
#     channel = 1
#     def increase_channel(self):
#         self.channel += 1
#     def show_channel(self):
#         print("Channel:", self.channel)
# remote1 = Remote()
# remote2 = Remote()
# remote1.increase_channel()
# remote1.show_channel()
# remote2.show_channel()

'''
4. Model a Real-World Entity with OOP  
Write a Python program that models a real-world entity—for example, a `BankAccount` class with attributes `owner` and `balance`, and methods `deposit(amount)` and `withdraw(amount)` that update the balance. Create two accounts with different owners and balances, perform deposits and withdrawals on each, and print the final balances. 
'''
# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance
#     def deposit(self, amount):
#         self.balance += amount
#     def withdraw(self, amount):
#         self.balance -= amount
#     def show_balance(self):
#         print(self.owner, "Balance:", self.balance)
# account1 = BankAccount("Rahul", 5000)
# account2 = BankAccount("Amit", 10000)
# account1.deposit(2000)
# account1.withdraw(1000)
# account2.deposit(3000)
# account2.withdraw(2000)
# account1.show_balance()
# account2.show_balance()

'''
5. Blend Functional and Object-Oriented Paradigms  
Write a Python program that uses both paradigms together: define a class `Product` with attributes `name` and `price`, and a method `apply_discount(percent)` that reduces the price. Then use a functional approach (a list, a `for` loop or `filter`/`map` with a lambda) to process a collection of `Product` objects—for example, filter products above a certain price and apply a discount to each. 
'''
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#     def apply_discount(self, percent):
#         self.price = self.price - (self.price * percent / 100)
# p1 = Product("Laptop", 50000)
# p2 = Product("Mouse", 500)
# p3 = Product("Keyboard", 2000)
# products = [p1, p2, p3]
# for p in products:
#     if p.price > 1000:
#         p.apply_discount(10)
# for p in products:
#     print(p.name, p.price)