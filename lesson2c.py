# python dictionary 
person={
    "firstname":"John",
    "lastname" : "Doe",
    "age": 22,
    "salary":44000,
    "favorite-color":["blue","green"]
}
print(person)
# accesing key value 
print(person["firstname"])
print(person["lastname"])
# update key value pairs  
person["age"]=34
print(person)
person ["firstname"]="Denis"
person["lastname"]="Kiarie"
print(person)

# adding a new key value pair 
person["passport"]="bhooo0jh"
print(person)
# delete the  salary 
del person["salary"]
del person["firstname"]
print(person)