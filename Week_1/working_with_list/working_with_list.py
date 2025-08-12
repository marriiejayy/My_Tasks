# Method1: Using square brackets
empty_list = []
print(empty_list)

# Method 2: Using the list() constructor
empty_list2 =list()
print(empty_list2)

# List of integers
numbers = [1, 2, 3, 4, 5]
print(numbers)

# List of strings
fruits = ["apple", "banana", "cherry"]
print(fruits)

# Mixed data types
mixed_list = ["Alice", 25, 5.8, True]
print(mixed_list) 

mixed_list = [25, 5.8]
print(mixed_list) 

# From a string (each character becomes an element)
chars = list("hello")
print(chars)

 # From a tuple
my_tuple = (10,20,30)
list_from_tuple = list(my_tuple)
print(list_from_tuple)

# From a range
numbers_range = list(range(12))
print(numbers_range)  

# Squares of numbers 0–4
squares = [x**2 for x in range(5)]
print(squares)

cubes = [x** 3 for x in range(8)]
print(cubes)

# Even numbers between 0–10
evens =[x for x in range(50) if x % 5 == 0]
print(evens)

# Matrix-like list
matrix = [[1, 2], [3, 4], [5, 6]]
print(matrix) 

# Accessing elements in a nested list
print(matrix[0])
print(matrix[0][1])

matrix_x =  [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(matrix_x[0][:2])

# Ordered Collection
fruits = ["mango", "orange", "banana", "pawpaw", "apple"]
print(fruits)
print(fruits[3])

# Mutable (Can Be Changed)
numbers = [1, 2, 3]
numbers[1] = 20 
print(numbers)

# Can Contain Different Data Types
mixed = [10, "Nigeria", 3.14, True]
print(mixed)  # [10, 'Nigeria', 3.14, True]

mixed = [10, "Nigeria", 3.14, True]
print(mixed)  # [10, 'Nigeria', 3.14, True]

# 5. Can Be Nested
nested_list = [[1, 2], ["a", "b"]]
print(nested_list)      
print(nested_list[1][1]) 

names = ["Ada"]
names.append("Bola")
names.append("Chidi")
print(names)  
print(pop[1])  
