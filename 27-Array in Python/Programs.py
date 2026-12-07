import array
'''
1. Create and Inspect an Array with Typecodes  
Write a Python program that imports the `array` module and creates three arrays:
- An integer array using typecode `'i'` with values `[10, 20, 30, 40]`
- A float array using typecode `'f'` with values `[1.5, 2.5, 3.5]`
- A byte array using typecode `'b'` with values `[1, 2, 3]`
Print each array, then call `buffer_info()` on the integer array.
'''
# #y Integer array
# a = array.array('i', [10, 20, 30, 40])
# #y Float array
# b = array.array('f', [1.5, 2.5, 3.5])
# #y Byte array
# c = array.array('b', [1, 2, 3])   
# print("Integer Array:", a)
# print("Float Array:", b)
# print("Byte Array:", c)
# print("Buffer Info:", a.buffer_info())

'''
2. Enforce Single Data Type  
Write a Python program that creates an integer array with typecode `'i'` containing `[1, 2, 3]`. Then attempt to append a float value like `4.7` to it. Run the program and document the error. 
'''
# a = array.array('i', [1, 2, 3])
# print("Original Array:", a)
# a.append(4.7)

'''
3. Array Operations: append, insert, pop, remove  
Write a Python program that creates an integer array with typecode `'i'` containing `[5, 10, 15]`. Then perform the following operations in order, printing the array after each step: append `20`, insert `12` at index 2, pop the last element, and remove the value `10`. Finally, convert the array to a list using `list()` and print it. 
'''
# a = array.array('i', [5, 10, 15])
# print("Original:", a)
# a.append(20)
# print("After Append:", a)
# a.insert(2, 12)
# print("After Insert:", a)
# a.pop()
# print("After Pop:", a)
# a.remove(10)
# print("After Remove:", a)
# print("List:", list(a))

'''
4. Iterate Over an Array with a for Loop  
Write a Python program that creates a float array using typecode `'f'` with values `[1.1, 2.2, 3.3, 4.4, 5.5]`. Use a `for` loop to iterate over the array and print each element along with its square. Then modify the program to compute and print the sum of all elements. 
'''
# a = array.array('f', [1.1, 2.2, 3.3, 4.4, 5.5])
# total = 0
# for x in a:
#     print("Number:", x, "Square:", x ** 2)
#     total += x
# print("Sum:", total)

'''
5. Array vs. List: Trade-offs in Practice  
Write a Python program with two versions that both store the numbers 1 through 5 and print each doubled value:
- Version A uses a list `[1, 2, 3, 4, 5]`
- Version B uses an array with typecode `'i'`
Both should use `for` loops. Then answer: if the list were changed to hold mixed types like `[1, "two", 3.0]`, which version would break and why? 
'''
# #y Version A: Using List
# a = [1, 2, 3, 4, 5]
# print("List Doubled Values:")
# for x in a:
#     print(x * 2)
# #y Version B: Using Array
# b = array.array('i', [1, 2, 3, 4, 5])
# print("Array Doubled Values:")
# for x in b:
#     print(x * 2)