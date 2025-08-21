# # 1.abs(x)
# # Return the absolute value(positive) of a number

# print(abs(-10))
# print(abs(190))

# # 2.round(x,n)
# # Used to round of numbers to n decimal places

# print(round(3.516822178, 3 ))
# print(round(2.7893939939))

# # 3.pow (x,y)
# # Raises x to power y

# print(pow(2,3))

# # 4.max (1,2,3...)
# # used to return the largest number
# print(max(5,78,34,2,1,6,957,45))

# # 5.min
# # used to return the smallest number
# print(min(5,78,34,2,1,6,957,45))

# # 6.sum()
# # Adds all elements in a list or tiples

# nums = [1,2,3,4]
# print(sum(nums))

# # 7.int(x)
# print(int(34.67895009))

# # 8.float(x)
# print(float(35))

# # 9. is_integer()
# num = 5



"""
Question

Ask a user to enter their first name and age
1.Print the name in uppercase using a string method
2.Print the age squared using a number method

"""


name = input("Enter your first name: ")
age = int(input("Enter your age: "))

print("Your name in uppercase is",name.upper())
print("Your age squared is" ,pow(age,2))


print(f"Your name in uppercase is {name.upper()}")
print(f"Your name is {name}")

