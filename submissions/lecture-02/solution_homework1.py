%%writefile character_card.py
# Lecture 2 homework: Character Card Generator v2
# Solution written together in Lecture 3

# 1. Ask 4 questions and store each answer in a variable
name = input("What's your character's name? ")
age = input("How old are they? ")
hometown = input("Where are they from? ")
superpower = input("What's their superpower? ")

# 2. Print the character card (6 lines of output)
print("=== CHARACTER CARD ===")
print("Name:", name)
print("Age:", age)
print("From:", hometown)
print("Superpower:", superpower)
print(name, "is", age, "years old, comes from", hometown, "and has the power of", superpower)
