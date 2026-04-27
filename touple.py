fruits = ("banana", "apple", "cherry", "guava", "mango")
# print(fruits)
# print(len(fruits))
# if "banana" in fruits:
#     print("Yes. We have banana")

# y = list(fruits)
# y[1] = "Orange"
# fruits = tuple(y)
# print(fruits)

# y = ("Orange", "Watermelon")
# fruits += y
# print(fruits)

# (first, second, third, fourth, fifth) = fruits
# print(second)

(first, second, *third) = fruits
# print(second)
# print(third)

# for x in fruits: 
#     print(x)

# for i in range(len(fruits)):
#     print(fruits[i])
    
# i = 0
# while i < len(fruits):
#     print(fruits[i])
#     i = i+1

mytuple = fruits * 2
print(mytuple)