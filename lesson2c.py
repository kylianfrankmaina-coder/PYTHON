# python dictionary
person={
    "firstname" :"john",
    "lastname"  : "Doe",
    "age"       : 22,
    "salary"    : 44000,
    "favourite color":["blue","green"]

}

print(person)

# accessing key value
print(person["firstname"])
print(person["lastname"])

# updating key value pairs
person("age")=34
print(person) 

# update the key value pairs
person["firstname"]="francis"
print(person)
# update the key value
person["lastname"]="maina"
print(person)

# adding a new key value pair
person["passort"]= "BHOOnh40"
print(person)

# delete the salary
del person["salary"]

print(person)

# delete the firstname
del person["firstname"]

print(person)
