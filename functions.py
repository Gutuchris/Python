# Defining a Function

# Syntax

# def function_name():
#     # BLOCK OF CODE
#     return value

# Example 1 - Without parameters

# def greet():
#     print("Hello,Welcone to Python functions")

# greet()


# # Example 2  - With parameters


# def greet(name):
#     print(f"Hello {name}, I hope you are doing fine")

# greet("James")

# def years(age):
#     print(f"Hello James ,I heard you are turning {age} years old")

# years(45)


# # Example 3 -With multiple parameters

# def add_numbers(a,b):
#     result = a + b
#     print("The sum is", result)

# add_numbers(10,20)
# add_numbers(90,90)
# add_numbers(12,30)



# def students(x,y):
#     print(f"The students who scored grade A and B respectively were {x} and {y}")

# students("Mary","Stacy")


# Return

# def add_numbers(a,b):
#     print(a+b)

# result = add_numbers(5,3)
# print(f"The sum is {result}")

# mult = 10 * result
# print(mult)



def reduce_numbers(x,y):
    return x - y
final_calc = reduce_numbers(60,20)
print(final_calc)


add_numbers = 100 + final_calc
print(add_numbers)







