# A tuple is like a list but it is written inside a parenthesis
# Characteristics
# 1.Ordered
# 2.Immutable
# 3.Can store multiple data types

# Why tuples are immutable

# fruits = ("apple","cherry","banana")
# fruits[1] = "mango"
# print (fruits)

# Tuple Methods

# 1.index()

fruits = ("apple","cherry","banana")
selected = fruits.index("banana")
print(selected)


# 2.count() - used to count how many times an item appears

numbers = (1,2,3,2,4,5,2,4,7,89,5,6,3,2,4)
print(numbers.count(1))




# Conversion of list to tuples and vice verser

# List to tuple
l = [1,2,3,4,5]
t = tuple(l)
print(t)

# Tuple to list

t = (6,7,8,9,10)
l = list(t)
print(l)

