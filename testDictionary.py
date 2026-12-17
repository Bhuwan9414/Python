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


user = {
    "name": "Bhuwan",
    "skills": ["Node.js", "Python", "SQL"],
    "address": {
        "city": "Udaipur",
        "state": "Rajasthan"
    }
}

print(user["skills"][1])
user["address"]["city"] = "jaipur"
user["skills"].append("typescript")
user["address"]["pincode"] = 313001


print(user)