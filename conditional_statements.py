# # Conditional Statements
# # Let you execute code only if certain conditions have been met

# # They include - if, elif , else

# # 1. if statement

# temperature = 30

# if temperature > 25:
#  print("It is hot today")


# age = 56
# if age > 18:
#  print("You are an adult")

# # 2 if...else
# # You can get two possible outcomes either True or False

# temperature = 20

# if temperature > 25:
#   print("It is very hot🔥")
# else:
#   print("It is cool today🥶")  


# # 3. if - elif - else statement

# age = 7

# if age < 10:
#   print("You are young")

# elif age < 20 :
#   print("You are a teenager")

# else:
#   print("You are old")

# # 4. Nested if
# # Nested element - an element inside another element
# # Used when a second condition should only be checked if the first is true.

# # Example 1
# age = 15
# has_licence = True

# if age >= 18:
#   if has_licence:
#     print("You can drive ")
#   else:
#     print("You need a licence ")
# else:
#   print("You are too young to drive")


# Example 2


grade = input("What grade did you score: ")
subject = input("What subject did you do: ")


if grade == "B+":
  if subject == "Physics":
    print("You are qualified to select Computer Science Course")
  else:
    print("You need to meet all the qualifications") 
else:
  print("This course is not for you")



# Question

"""
You are creating a program for a coffee shop ordering system.
The shop sells three drinks.Print the following if any of the drinks are selected

1.latte - print("Making a Latte...")
2.Espresso - print("Brewing an Espresso...")
3.Cappuccino - print("Preparing a cappuccino...")

# Required
1.Use inputs to get the users choice
2.Use conditional statements

"""



order = input("☕ Welcome to Python Café! What would you like to order? ").lower()

if order == "latte":
    print("🥛 Making a Latte... ☕")
elif order == "espresso":
    print("⚡ Brewing an Espresso... ☕")
elif order == "cappuccino":
    print("🍫 Preparing a Cappuccino... ☕")
else:
    print("❌ Sorry, we don't have that item on our menu.")


order = input("Enter what you would like please")

if order == "latte":
    print("making a latte...")
elif order == "expresso":
    print("brewing an expresso...")
elif order == "cappuccino":
    print("preparing cappuccino...")
else:
    print("we dont offer that thanks for visiting")

