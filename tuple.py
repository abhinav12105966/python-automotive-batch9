# tuple - collection which is ordered and unchangeable, used to group together related data.

student = ("Bro", 21, "male")

# Count occurrences of "Bro" in the tuple
print(student.count("Bro"))

# Find index of "male" in the tuple
print(student.index("male"))

# Iterating through the tuple
for i in student:
    print(i)

# Check if "Bro" is in the tuple
if "Bro" in student:
    print("Bro is here!")
