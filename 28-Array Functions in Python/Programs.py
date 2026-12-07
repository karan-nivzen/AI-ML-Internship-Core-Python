import array
'''
1. Array Methods: append and reverse  
Write a Python program that imports the `array` module and creates an integer array with typecode `'i'` containing `[1, 2, 3, 4]`. Use `append()` to add the value `5`, print the array, then use `reverse()` to flip the order and print it again. 
'''
# arr = array.array('i', [1, 2, 3, 4])
# arr.append(5)
# print("After Append:", arr)
# arr.reverse()
# print("After Reverse:", arr)

'''
2. Reference Semantics: The Shared Array Bug  
Write a Python program that creates an integer array `arr1 = array('i', [10, 20, 30])`, then assigns `arr2 = arr1`. Append `40` to `arr2` and print both `arr1` and `arr2`. Answer: why does `arr1` also show the new value? Then fix the program by creating a true independent copy using the `array()` constructor with `.tolist()`, and confirm that modifying the copy no longer affects the original. 
'''
# arr1 = array.array('i', [10, 20, 30])
# arr2 = arr1
# arr2.append(40)
# print("arr1:", arr1)
# print("arr2:", arr2)
# #y Creating an independent copy
# arr3 = array.array('i', arr1.tolist())
# arr3.append(50)
# print("Original Array:", arr1)
# print("Copied Array:", arr3)

'''
3. Copy with Dynamic Typecode  
Write a Python program that creates an array (you may use `'i'` or `'f'`) and makes an independent copy without hardcoding the typecode. Use `arr.typecode` to retrieve the type dynamically and pass it to the `array()` constructor along with the original's elements. Modify the copy and verify the original is unchanged. 
'''
# arr = array.array('i', [10, 20, 30])
# #y Create independent copy
# arr_copy = array.array(arr.typecode, arr)
# arr_copy.append(40)
# print("Original:", arr)
# print("Copy:", arr_copy)

'''
4. Memory-Efficient Copy with a Generator Expression  
Write a Python program that creates a moderately sized integer array, then creates a copy using a generator expression instead of converting to a list first:
```python
arr_copy = array(arr.typecode, (x for x in arr))
```
Then write a second version that copies via `array(arr.typecode, arr.tolist())`. Modify the copy in both cases and confirm the originals are untouched. diate list (saving memory) at a slight cost of processing time, making it preferable for large arrays or memory-constrained environments.
'''
# arr = array.array('i', [10, 20, 30, 40, 50])
# #y Version 1: Using Generator Expression
# arr_copy1 = array.array(arr.typecode, (x for x in arr))
# arr_copy1.append(60)
# print("Original:", arr)
# print("Generator Copy:", arr_copy1)
# #y Version 2: Using tolist()
# arr_copy2 = array.array(arr.typecode, arr.tolist())
# arr_copy2.append(70)
# print("Original:", arr)
# print("List Copy:", arr_copy2)

'''
5. Build an Array from User Input  
Write a Python program that creates an empty integer array using `array('i')`, then uses a loop to prompt the user for numbers (e.g., 5 values) and `append()` each one to the array. After populating, print the array, print its `buffer_info()`, and create a memory-efficient copy using a generator expression. 
'''
# arr = array.array('i')
# #y Taking 5 numbers from user
# for i in range(5):
#     num = int(input("Enter a number: "))
#     arr.append(num)
# print("Original Array:", arr)
# print("Buffer Info:", arr.buffer_info())
# #y Memory-efficient copy
# arr_copy = array.array(arr.typecode, (x for x in arr))
# print("Copied Array:", arr_copy)