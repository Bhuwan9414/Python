# numbers = {1,2,3,4,4,5}

# print(numbers)

# a = {} # this creates an empty dictionary, not a set
# b = set() # this creates an empty set, not a dictionary

# print(type(a))
# print(type(b)) 


# numbers = {1, 2, 3, 4, 5}

# numbers.add(6)  # Adding a single element to the set

# numbers.update([7, 8, 9])  # Adding multiple elements to the set

# numbers.remove(3)  # Removing an element from the set

# numbers.discard(8)  # Discarding an element that may not exist (no error if it doesn't)

# print(numbers)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

c = a | b  # Union of sets a and b (all unique elements from both sets)
d = a & b  # Intersection of sets a and b (only elements common to both sets)
e = a - b  # Difference of sets a and b (elements in a but not in b)
print(c)