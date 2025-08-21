# STRING METHODS

# 1. upper ()

greeting = "hello"
print(greeting.upper())

# 2. lower()

greeting = "HOW ARE YOU"
print(greeting.lower())

# 3. title ()
# Used to capitalize the first letter of a words in a string

text = "hello there i am also learning python"
print(text.title())


# 4.Capitalize
# used to capitalize only the first letter of the first word in a string

text = "python is a very easy and fun programming language"
print(text.capitalize())


# 5.strip

fruit = "     mango      "
print(fruit.strip())



# 6.replace ()

interest = "I love Javascript more than Python"
print(interest.replace("Javascript", "Kotlin"))


# 7.count (sub)
# Counts the number of occurrences of a substring(letter)

fruit = "banana"
print(fruit.count("n"))

# 8.starts with(prefix)
# Checks if a string starts with a certain substring

languages = "python"
print(languages.startswith("py"))

# 9.ends with(suffix)

images = "image1.jpeg"
print(images.endswith(".jpeg"))

# 10.split()

passion = "I love Python"
print(passion.split())


# 11. swapcase ()
# swaps uppercase to lowercase and vice versa

word = "THis LanGUaGe iS Called PythON"
print(word)
print(word.swapcase())

# 12. lstrip ()
# used to remove white spaces on the left 

fruit = "     Watermelon     "
print(fruit)
print(fruit.lstrip())

# 13. rstrip()
# used to remove white spaces on the right

fruit = " Apple                                     "
print(fruit)
print(fruit.rstrip())


# 14. format()
# used to insert values into a place holder {}

sentence = "Hello {} I had  you are turning {} years old next year"
print(sentence.format("John", 40 ))


# 15. join ()
# Joins a list of items into one string

cars = ["I", "love", "both","Audi","and","Bmw"]
print(cars)
print("".join(cars))
