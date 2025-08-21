# Dictionary
# A collection of key-value pairs
# Refer back to js objects

# Example
# my_dict = {
#     "name": "James",
#     "age": 40,
#     "country":"Kenya"
# }
# print("printing all the items in the duictionary",my_dict)


# Accessing Dictionary Items

# info = {
#     "name": "James",
#     "age": 40,
#     "country":"Kenya",
   
# }

# print(info["name"])
# print(info["age"])

# print(info.get("country"))


# Updating,adding and removing items

# info = {
#     "name": "James",
#     "age": 40,
#     "country":"Kenya",
   
# }

# # Change /update an item

# info["country"] = "USA"
# print("Updating items",info)

# # Add an item

# info["hobby"] = "coding"
# print("Adding items",info)

# # Remove an item
# # 1.Removing a key using pop

# info.pop("age")
# print("Remove the key",info)

# # 2.Using delete
# del info["country"]
# print("Using delete",info)


# # 3.using clear to removing everything

# info.clear()
# print(info)



# Dictionary Methods
# Example We are going to be using

personal_info = {
    "name":"Mike Sonko",
    "age": 40,
    "location":"Karen",
    "Talent":"Singing",
    "Occupation":"Software Developer",
    "Gender":"Male"
}
print(personal_info)

# 1.dict.keys() - Used to return all the keys in a dictionary

print(personal_info.keys())

# 2.dict.values - Used to return values in a dictionary

print(personal_info.values())

# 3.dict.items - Used to return key-value pairs as a tuple

print(personal_info.items())

# 4.dict.get(key) - Return the value for the given key

print(personal_info.get("location"))
print(personal_info.get("Occupation"))

# 5.dict.copy - used to create a shallow copy of the dictionary

copy_personal = personal_info.copy()
print(copy_personal)


