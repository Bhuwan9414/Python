# user = {
# "name": "Bhuwan",
# "role": "Backend Developer",
# "salary": 75000
# }

# print(user["name"])

# print(type(user))

# print(user.items()) # returns a list of tuples 

# print(user.keys()) # returns all the keys of the dictionary

# print(user.values()) # returns the values of the dictionary

# user.update({"salary": 80000}) # changes the salary of the user to 80000 which proves dictionary is mutable

# user.update({"age" : 21}) # we can also add a new key in the dictionary with update

# print(user.get("firstName")) # returns none if the keys does not exist

# print(user["firstname"])  # returns error if we try to access an undeclared key

# user["isActice"] = "true"  # adds this prop in the dictionary

# user.pop("salary")

# user.popitem()

# del user["salary"] # deletes a specific entry

# user.clear() # removes all entries

# print(user.keys())

# print(user.values())

# print(user)


# user = {
#     "name": "Bhuwan",
#     "skills": ["Node.js", "Python", "SQL"],
#     "address": {
#         "city": "Udaipur",
#         "state": "Rajasthan"
#     }
# }

# print(user["skills"][0])
# # Node.js

# print(user["address"]["city"])
# # Udaipur


user = {
    "name": "Bhuwan",
    "age": 24,
    "age": 25
}

print(user)

