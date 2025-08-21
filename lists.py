# Characteristics of Lists
# # 1.Ordered
# # 2.Mutable (changeable)
# # 3.They can store multiple datatypes

# # Examples
# # List of numbers

# number = [1,2,3,4,5]
# print(number)

# # List of strings

# fruits = ["apple", "banana", "mango"]
# print (fruits)

# # List of mixed data
 
# mixed = [1, "hello", 3.5, True]
# print (mixed)


# # Why lists are Mutable
# fruits = ["apple","cherry","banana"]
# fruits[1] = "mango"
# print(fruits)


# Lists Methods
# 1.append - To add an item at the end of the list

fruits = ["apple","banana"]
fruits.append("Orange")
print(fruits)

# 2.insert - Used to add an item in your list at a specific index

fruits = ["mango","orange"]
fruits.insert(1, "Guava")
print(fruits)

# 3.remove 

cars = ["bmw","audi","toyota"]
cars.remove("bmw")
print(cars)

# 4.pop() - removes items by index


fruits = ["orange","mango","banana","apple"]
fruits.pop(1) 
fruits.pop()
print(fruits)

# 5.index () - It is used to find an index of an item

numbers = [10,20,30,40,50,60,70]
print(numbers.index(50))


# 6.sort() - sorts the list

nums = [5,8,0,4,89,23,6,2,100]
nums.sort()
print(nums)

nums.sort(reverse=True)
print(nums)

# 7.copy() - copy a list

fruits = ["apple", "banana","mango","orange","guava"]
new_list = fruits.copy()
print(new_list)

# 8.extend () - used to add multiple items at the same time

a = [1,2,3]
b = [4,5,6,7,8,9,10]
a.extend(b)
print(a)

# 9.count ()
numbs = [1,2,3,3,3,4,5,6,8,9,2,6,7,8,9,34,7,8,9]
print(numbs.count(34))