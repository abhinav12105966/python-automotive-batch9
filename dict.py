# Dictionary of students
# Key   -> Roll number
# Value -> (First Name, Surname)

students = {
    1: ("Abhinav", "Singh"),
    2: ("Amit", "Verma"),
    3: ("Rahul", "Singh"),
    4: ("Neha", "Gupta"),
    5: ("Amit", "Kumar"),     # Same first name, different surname
    6: ("Priya", "Mehta"),
    7: ("Sonal", "Patel"),
    8: ("Rohit", "Yadav"),
    9: ("Neha", "Singh"),     # Same first name, different surname
    10: ("Ankit", "Jain"),
    11: ("Pooja", "Malik"),
    12: ("Ravi", "Sharma"),
    13: ("Ravi", "Kumar"),    # Same first name, different surname
    14: ("Kiran", "Rao"),
    15: ("Simran", "Kaur"),
    16: ("Aman", "Bansal"),
    17: ("Aman", "Shukla"),   # Same first name, different surname
    18: ("Nitin", "Agarwal"),
    19: ("Kajal", "Verma"),
    20: ("Rohit", "Sharma")   # Same first name, different surname
}

# Dictionary to store students with unique first names
unique_students = {}

# List to keep track of first names already added
seen_names = []

# Loop through each student in the dictionary
for roll, (first_name, surname) in students.items():

    # Check if the first name is not already present
    if first_name not in seen_names:

        # Add the student to unique_students
        unique_students[roll] = (first_name, surname)

        # Store the first name to avoid duplicate entries
        seen_names.append(first_name)

# Print the final result
print("Students after removing duplicate first names:\n")

# Display students with unique first names
for roll, (first_name, surname) in unique_students.items():
    print("Roll:", roll, "Name:", first_name, surname)
