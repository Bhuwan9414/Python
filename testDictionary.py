# student = {
#     "Name" : "Bhuwan",
#     "Age" : 21,
#     "Marks" : 75,
#     "City" : "Udaipur"
# }

# print(student)
# print(type(student))
# print( student["Name"])

# user = {
#     "name": "Bhuwan",
#     "age": 24,
#     "role": "Developer"
# }

# user["age"] = 25
# user["salary"] = 50000
# user["role"] = "backend developer"

# print(user)


# user = {
#     "name": "Alex",
#     "age": 25
# }

# print(user.get("salary", 0))

# product = {
#     "name": "Laptop",
#     "price": 60000,
#     "stock": 10,
#     "brand": "HP"
# }

# a = product.pop("stock")
# b = product.pop("brand")

# print(a)
# print(b)

# marks = {
#     "Maths": 90,
#     "English": 80,
#     "Computer": 95
# }

# print(marks.keys())
# print(marks.values())
# print(marks.items())
# print(len(marks))


# translated = {

#     "bhuwan" : 21,
#     "gunnu" : 16,
#     "surendra" : 42,
#     "manju" : 40

# }

# a = input("enter the name of the user to know their age : ")

# for key, value in translated.items():
#     if key == a.lower() : 
#         print(f"age is : {value}")
#         break;
#     else :
#         print("user does not exist")

# user = {
#     "name": "Bhuwan",
#     "email": "bhuwan@example.com",
#     "role": "Developer"
# }

# if "name" in user:
#     print("user is present")
# else : 
#     print("user does not exist")

# if "Developer" in user.values() :
#     print("Dev exists")
# else :
#     print("dev does not exist")


# user = {
#     "name": "Bhuwan",
#     "skills": ["Node.js", "Python", "SQL"],
#     "address": {
#         "city": "Udaipur",
#         "state": "Rajasthan"
#     }
# }

# print(user["skills"][1])
# user["address"]["city"] = "jaipur"
# user["skills"].append("typescript")
# user["address"]["pincode"] = 313001



# print(user)


# personal = {
#     "name": "Bhuwan",
#     "age": 24
# }

# professional = {
#     "role": "Backend Developer",
#     "experience": 1
# }

# a = personal | professional

# print(a)


# users = [
#     {"id": 1, "name": "Alex", "age": 25},
#     {"id": 2, "name": "John", "age": 28},
#     {"id": 3, "name": "David", "age": 22}
# ]

# print(users[1]["name"])
# users[2]["age"] = 23

# users.append({
#     "id": 4, "name": "bhuwan", "age": 22
# })

# users.pop(0)

# print(users)


# marks = {
#     "Maths": 90,
#     "English": 85,
#     "Science": 95,
#     "Computer": 98
# }

# print(sum(marks.values()))

# print(sum(marks.values()) / len(marks))

# print(max(marks.values()))

# print(min(marks.values()))

# response = {
#     "success": True,
#     "data": {
#         "id": 101,
#         "name": "Bhuwan",
#         "email": "bhuwan@example.com",
#         "password": "hashed_password",
#         "role": "user"
#     }
# }

# data = {
#     "name": "Alex",
#     "age": 24,
#     "age": 30
# }

# print(data)
# print(len(data))

# a = {"name": "Alex", "age": 24}

# b = a

# b["age"] = 30

# print(a)
# print(b)

# a = {"name": "Alex", "age": 24}

# b = a.copy()

# b["age"] = 30

# print(a)
# print(b)


a = {
    "name": "Alex",
    "skills": ["Python", "SQL"]
}

b = a.copy()

b["skills"].append("Node.js")

print(a)
print(b)