# number = -45

# if number==0:
#     print("zero")
# elif number<0:
#     print("negative")
# else:
#     print("positive")

# number = 20

# if number%2==0:
#     print("even")
# else:
#     print("odd")

# num1 = 6
# num2 = 45
# num3 = 30

# if num1>num2 and num1>num3:
#     print("num1")
# elif num2>num1 and num2>num3:
#     print("num2")
# else:
#     print("num3")

# marks = 65

# if marks<30:
#     print("D")
# elif marks>=30 and marks<=60:
#     print("C")
# elif marks>60 and marks<=70:
#     print("B")
# else:
#     print("A")

# word = " "

# if word:
#     print("not empty")
# elif word.isspace():
#     print("contains whitespaces")
# else:
#     print("empty")


# a = 2018

# if a%400==0:
#     print("leap year")
# else:
#     print("not a leap year")

# username = "bhuwan"
# password = 12345

# a = input("enter username")
# b = int(input("enter password"))

# if a==username and b==password:
#     print("login success!!!")
# else:
#     print("invalid creds")

# role = "fgf"

# match role:
#     case "admin":
#         print("admin")
#     case "user":
#         print("user")
#     case "dev":
#         print("dev")


appointment = {
    "isBooked": True,
    "isBusinessOpen": False,
    "isUserAuthenticated": False
}


if appointment["isUserAuthenticated"]==False:
    print("Unauthorized")
elif appointment["isBusinessOpen"]==False:
    print("business is closed")
elif appointment["isBooked"]==True:
    print("already booked")