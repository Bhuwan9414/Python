# name = "bhuwan"

# # newStr = name[0:3] # will return "bhu" 0th index will be included while 3 will not be included

# # print(newStr)


# print(name[:4]) # output will be "bhuw" coz empty start is treated as 0 by default
# print(name[2:]) # output will be "uwan" coz empty end index is taken as length of the string by default

# slicing with skip value

# word = "abcdefghi"

# print(word[1:6:2])  # o/p will be "bdf"

# a = "bhuwan"

# print(len(a)) 

#  BASIC STRING FUNCTIONS IN PYTHON

# name = "surendra"

# print(len(name))
# print(name.lower())
# print(name.upper())
# print(name.capitalize())
# print(name.title())
# print(name.swapcase())


# a = "my name is bhuwan\ni live in udaipur"
# print(a)

# print("He said \"Hello\"")


#  PRACTICE SET

# a = input("enter name")

# print("good afternoon", a)


# letter = '''
#         Date <name>,

#         you are selected for dev.

#         joining data : <date>

#         thankyou
#         '''

# letter = letter.replace("<name>", "Bhuwan")

# letter = letter.replace("<date>", "15/10/2026")

# print(letter)


# name = "  bhuwan  "

# if name.strip():
#     print(True)
# else:
#     print(False)

# print(name)


# name = "hello     bhuwan"

# print(name)

# if "  " in name :
#     name = " ".join(name.split())
#     print("double space detected and fixed it")
#     print(name)
# else : 
#     print("no double space detected")


letter = "Dear bhuwan,\n\n you are doing great keep it up.\n\n Thanks"

print(letter)