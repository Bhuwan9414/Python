# numbers = [10, 20, 10, 30, 40, 20, 50]

# newSet = set(numbers)

# print(newSet)

# newNumbers = list(newSet)
# print(newNumbers)

# a = {10, 20, 30, 40, 50}
# b = {30, 40, 50, 60, 70}

# # c = a | b
# # print(a)

# # c = a-b
# # print(c)

# c = a^b
# print(c)

# name = "programming"

# uniqueChars = set()

# for i in name:
#     uniqueChars.add(i)

# print(len(uniqueChars))

# print(type(uniqueChars))

# required_skills = {"Python", "SQL", "Docker", "Git"}
# candidate_skills = {"JavaScript", "SQL", "Git", "Node.js"}

# alreadyHasSkills = required_skills & candidate_skills

# print("the candidate matches these skills : ", list(alreadyHasSkills))

# missingSkills = required_skills - candidate_skills

# print(missingSkills)

# additionalSkills = candidate_skills - required_skills

# print(additionalSkills)

# loops and ranges

# for i in range(0, 50):
#     if i%2==0:
#         print(i)

# a = int(input("Enter the number to print the table : "))

# for i in range(1,11):
#     print(a, "*", i, "=", a*i)

# numbers = [10, 25, 35, 40, 50]

# sum = 0

# for i in numbers:
#     sum+=i

# print(sum)

# text = "Hello Python"

# vowels = 0
# consonants = 0

# for i in text:
#     if i in "aeiou":
#         vowels+=1
#     else:
#         consonants+=1

# print("vowels : ", vowels)
# print("consonants: ", consonants)

# numbers = [34, 12, 89, 45, 67, 23]

# maxi = 0
# for i in numbers:
#     if i>maxi:
#         maxi=i

# print(maxi)

# numbers = [12, 15, 18, 21, 24, 27, 30]

# even = []
# odd = []

# for i in numbers:
#     if i%2==0:
#         even.append(i)
#     elif i%2!=0:
#         odd.append(i)

# print(even)
# print(odd)

# numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]

# freq = {}

# print(type(freq))

# print(freq)

# for num in numbers:
#     if num in freq:
#         freq[num] +=1
#     else:
#         freq[num]=1

# print(freq)

# reverse a string

# text = "bhuwan"

# for i in range(6,0,-1):
#     print(i)
    
    
# i = 10

# while i>0:
#     print(i)
#     i-=1

# n = 5    
# res = 1

# while n>0:
#     res *= n
#     n-=1

# print(res)

# number = 12345
# summ = 0

# while number>0:
#     digit = number % 10
#     summ += digit
#     number = number // 10
# print(summ)

# currentPass = "bhuwan123"

# a = input("Enter your password")
# print(a)
# # isCorrect = False

# while a != currentPass:
#     a=input("enter correct password")

# print("login successfull")

# numbers = [10, -1, 30, -5, 40, -10]

# for i in numbers:
#     if i<0:
#         break;

# print(i)

# for i in range(1,21):
#     if i % 3 == 0:
#         continue
#     print(i)

# correctPass = "bhuwan123"
# cnt = 0
# # a = input("Enter your password")
# # cnt+=1

# while cnt<3:
#         a = input("Enter your password : ")
#         cnt+=1
#         if a == correctPass:
#             print("login success")
#             break
#         else:
#             print("incorrect password")

# if cnt == 3 and a!=correctPass:
#         print("Max attempt reached")


# users = [
#     {"name": "Alex", "isActive": True},
#     {"name": "John", "isActive": False},
#     {"name": "David", "isActive": True},
#     {"name": "Sam", "isActive": False}
# ]

# activeUsers = []

# for i in users:
#     if i["isActive"] == True:
#         activeUsers.append(i["name"])

# print(activeUsers)


# users = [
#     {"id": 101, "name": "Alex"},
#     {"id": 102, "name": "John"},
#     {"id": 103, "name": "David"}
# ]

# search_id = 10232
# found = False
# for i in users:
#     if i["id"] == search_id:
#         print(i)
#         found = True
#         break

# if found == False:
#     print("user not found")


slots = [
    {"time": "09:00", "isBooked": True},
    {"time": "09:30", "isBooked": False},
    {"time": "10:00", "isBooked": True},
    {"time": "10:30", "isBooked": False},
    {"time": "11:00", "isBooked": False}
]

availableSlots = []
cnt = 0
for i in slots:
    if i["isBooked"] == False:
        availableSlots.append(i["time"])
        cnt+=1

print(availableSlots)
print(cnt)