# Programming Club - Lecture 4: Making Decisions
#
# Run it: click the Run button (top right in VS Code),
# then click inside the TERMINAL at the bottom and type your answers.
# When it asks for a number, type digits (13), not words (thirteen).

print("=== REVIEW: numbers and math ===")
name = input("What's your name? ")
age = int(input("How old are you? "))   # int() turns text into a number
print("Hi,", name)
print("Next year you'll be", age + 1)

print()
print("=== 1. if / else: can you vote? ===")
if age >= 18:
    print("You can vote!")
else:
    print("Not yet! Years to wait:", 18 - age)

print()
print("=== 2. elif: grade calculator ===")
score = int(input("Your test score (0-100): "))
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Keep practicing, you'll get there!")

print()
print("=== 3. Even or odd? ===")
number = int(input("Pick any whole number: "))
if number % 2 == 0:          # % gives the remainder after dividing
    print(number, "is even")
else:
    print(number, "is odd")

print()
print("=== 4. Secret password ===")
password = input("Say the secret word: ")
if password == "python":     # == asks "are these the same?"
    print("Welcome to the club!")
else:
    print("Access denied!")
