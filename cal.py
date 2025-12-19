# Simple Interest Program

def simple_interest(p, r, t):
    si = (p * r * t) / 100
    return si

# Input from user
principal = float(input("Enter Principal: "))
rate = float(input("Enter Rate of Interest: "))
time = float(input("Enter Time: "))

# Function call
result = simple_interest(principal, rate, time)

# Output
print("Simple Interest is:", result)