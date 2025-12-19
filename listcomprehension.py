# list comprehension = a way to create a new list with less syntax
# can mimic certain lambda functions, easier to read

# syntax examples:
# list = [expression for item in iterable]
# list = [expression for item in iterable if condition]
# list = [expression if/else for item in iterable]

# Example using a normal loop to create squares
# squares = []                  # create an empty list
# for i in range(1,11):         # create a for loop
#     squares.append(i * i)     # define what each loop iteration should do
# print(squares)

# Example using list comprehension to create squares
# squares1 = [i**2 for i in range(1,11)]
# print(squares1)

# Example: pass/fail list using list comprehension
students = [100, 90, 80, 70, 60, 50, 40, 30, 0]

# Using list comprehension with if/else
# If the student marks >= 60, keep the marks; else mark as 'Failed'
pass_students = [i if i >= 60 else "Failed" for i in students]

print(pass_students)
