cars = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "colors": ["red", "white", "blue"]
}

# print(cars)
# print(len(cars))

# print(cars["model"])
# x = cars.get("year")
# print(x)

# if "brand" in cars:
#     print ("Yes. it is in")

# cars['year'] = 2039
# print(cars["year"])

# cars.update({"year": 2018})
# print(cars["year"])

# cars.pop("year")
# print(cars)

# cars.popitem()
# print(cars)

# for x in cars:
#     print(x, ':', cars[x])

# newCar = cars.copy()
# print(newCar)

# myNewCar = dict(cars)
# print(myNewCar)

myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}

# print(myfamily["child2"]["year"])
# for x, obj in myfamily.items():
#     # print(x)
#     for y in obj:
#         print(y + ": ", obj[y])