fruits = {"banana", "apple", "cherry", "guava", "mango"}
fruits2 = {"lychee", "Gab"}
# myFruits = {"banana", "mango", "pineapple", "banana"}

# print(len(fruits))

# for x in fruits:
#     print(x)

# print("banana" in fruits)

# fruits.remove("banana")
# print(fruits)

# fruits.discard("banana")
# print(fruits)

# fruits.clear()
# print(fruits)

# del fruits
# print(fruits)

# allFruits = fruits.union(fruits2)
# allFruits = fruits | fruits2
# print(allFruits)

# fruits.update(fruits2)
# print(fruits)

busket1 = {"banana", "orange", "pineapple"}
busket2 = {"Watermelon", "banana", "apple"}

# mybusket = busket1.intersection(busket2)
# mybusket = busket1 & busket2
# print(mybusket)

# busket1.intersection_update(busket2)
# print(busket1)

# differenceFruit = busket1.difference(busket2)
# differenceFruit = busket1 - busket2
# print(differenceFruit)

# busket1.difference_update(busket2)
# print(busket1)

# symetricDiff = busket1.symmetric_difference(busket2)
# symetricDiff = busket1^busket2
# print(symetricDiff)

# busket1.symmetric_difference_update(busket2)
# print(busket1)

x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))