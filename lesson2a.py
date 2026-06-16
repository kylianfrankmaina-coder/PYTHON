# python list
cars=["honda","mazda","mercedes","volkswagen","surf"]

# show output
print(cars)

# print item at a given index
# NB:we count from zero index
print(cars[3])

print(cars[2])

# appending new item
# NB:adds at the end of list
cars.append("BMW")
# show output
print(cars)

# appending new item
# NB:adds at the end of list
cars.append("audi")
# show output
print(cars)

# slicing
print(cars[0:2])

print(cars[0:4])

# inserting item at a given index
cars.insert(2,"toyota")
print(cars)

cars.insert(4,"volvo")
print(cars)