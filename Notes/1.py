fruits = ["apple", "banana", "mango"]
print(fruits[-1])
print(fruits[-2])
print(fruits[0:2])

fruits = ["apple", "banana", "mango"]

fruits.append("orange")    # add to end
fruits.remove("banana")    # remove by value
fruits.insert(1, "grape")  # insert at position
print(fruits.index("mango")) # find position of item
print(fruits)