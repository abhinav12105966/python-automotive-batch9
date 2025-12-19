# Set concept example

mySet = {"apple", "banana", "pomegranate", "apple", 0, False, 2}

mylist = ["a", "b"]
mySet2 = {"a", "n"}

print(mylist)

empty_set = set()
empty_dict = {}

print(type(mySet))  # data type

# Convert list to set to use add/discard
mylist = set(mylist)
mylist.add(10)
mylist.discard(10)

mySet.update(mylist)

count = len(mySet)

print(mySet | mySet2)   # union
print(mySet & mySet2)   # intersection

for fruit in mySet:
    print(fruit)

# true = 1
# false = 0
