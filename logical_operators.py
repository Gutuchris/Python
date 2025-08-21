# Logical Operators
# Used to cobine conditional statements or make complex decisions
# They include and, or and not
# 1. and

# age = 18
# has_ticket = False

# if age >= 18 and has_ticket:
#     print("You are allowed to enter")
# else:
#     print("Access denied")

# 2.or

# is_vip = False
# has_ticket = False

# if is_vip or has_ticket:
#     print("You can attend the concert")
# else:
#     print("You need a ticket or VIP status to enter")


# 3.not
# Used to flip the truth of a value
# If smth is true not makes it false and vice verser


is_raining = False

if not is_raining:
    print("You can go outside without an umbrella")
else:
    print("Take an umbrella with you")


# Question
"""
You are  progamming the entry system for a members - only gym

The rules are:
1.A person can enter if they are a member and their membership is still active 
2.A person can also enter if they have a guest pass
3.If a person is banned ,they cannot enter even if they meet the other requirements
4.If none of the above is true ,deny entry

# Required 
Use logical operators and conditional statements

"""


is_member = True
membership_active = True
has_guest_pass = False
is_banned = False

if is_banned:
    print("Access Denied! You are banned from the gym ")
elif is_member and membership_active or has_guest_pass:
    print("Welcome! Enjoy your workout.")
else:
    print("Access Denied, You need to be a member and your membership should be active or you have a guest pass")



