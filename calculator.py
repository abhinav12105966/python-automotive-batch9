"""
1. Calculator function (add, subtract, multiply, divide)
2. Progress function to check Physics result (Pass/Fail)

"""

# Calculator Function
def calculator(num1, num2, operation):
    """
    Performs basic arithmetic operations.
    operation: add, sub, mul, div
    """

    if operation == "add":
        return num1 + num2

    elif operation == "sub":
        return num1 - num2

    elif operation == "mul":
        return num1 * num2

    elif operation == "div":
        if num2 == 0:
            return "Error: Division by zero"
        return num1 / num2

    else:
        return "Error: Invalid operation"


#  Progress / Boolean Function 
def is_physics_pass(marks):
    """
    Checks if the student passed Physics.
    Returns True if marks > 60, otherwise False.
    """

    return marks > 60
# Calculator examples
print("Addition:", calculator(20, 10, "add"))
print("Subtraction:", calculator(20, 10, "sub"))
print("Multiplication:", calculator(20, 10, "mul"))
print("Division:", calculator(20, 10, "div"))

# Physics result check
physics_marks = 72

if is_physics_pass(physics_marks):
    print("Physics Result: Pass")
else:
    print("Physics Result: Fail")
