# Types of loops in python

# 1.for loop
# 2.While loop


# 1.For Loop
# It is used when you want to iterate(go through ) a sequence like a list,tuple,string or range

# Syntax

# for i in sequence
# #  code block

# Example using list

# fruits = ["apple","banana","mango","cherry"]

# for i in fruits:
#     print(i)
    
# Example using tuples

# students = ("John","Sam","Peter","Ken")

# for student in students:
#     print(student)

# cars = ["Toyota","Audi","Ford","Bmw"]

# for car in cars:
#     print("I love ", car)

# Example using strings

# language = "Python"

# for i in language:
#     print(i)



# Range
# Syntax

# range(start,stop)

# for i in range(1,6):
#     print(i)
   

# Example (Football ticket)

# buyers = ["Chris","Ann","James","Peter"]

# for buyer in buyers:
#     print("Ticket confirmed for", buyer)

# Break
# Immediately stops the loop even if the condition is true
# STOp immediately

# for i in range(1,10):
#     if i == 5:
#         break
#     print(i)

# # Continue
# # Skips the current iteration and jumps to the next one
# # Skip this one ,move on to the next one

# for i in range(1,6):
#     if i == 3:
#         continue
#     print(i)



# 2. While loop
# It keeps running as long as the condition is True

# Syntax

# while condition:
 # code block


# Example 1

# count = 1
# while count <= 5:
#     print(count)
#     count += 1


# count=10
# while count >=1:
#     print(count)
#     count-=1



# tickets = 5
# while tickets > 0:
#     print(f"Tickets left: {tickets}")
#     buy = int(input("How many tickets do you want? "))

#     if buy <= tickets:
#         tickets -= buy
#         print(f"✅You bought {buy} tickets.")

#     else:
#         print("Not enough tickets😭")

# print("🎉All tickets sold out ")


user = input("Enter your name: ")
password = "pass123"
user_input = input("Enter password: ")

while user_input != password:
    user_input = input("Enter password: ")

print(f"Welcome {user}")

