import sys

# Open a file to store the output
file = open("table.txt", "w")

# Redirect output to the file
sys.stdout = file

# Program logic
num = 8
print("Multiplication Table of", num)

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# Close the file
file.close()
