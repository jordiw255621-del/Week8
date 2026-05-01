# Teaching f-strings in Python

# 1. Basic variables
name = "Jordan"
age = 20
score = 95.5

# 2. Basic f-string usage
print(f"Hello, {name}!")
print(f"You are {age} years old.")
print(f"Your score is {score}.")

# 3. Doing math inside an f-string
print(f"Next year, you will be {age + 1}.")
print(f"Double your score is {score * 2}.")

# 4. Calling functions inside f-strings
def greet(person):
    return f"Nice to meet you, {person}!"

print(greet(name))

# 5. Formatting numbers
pi = 3.1415926535
print(f"Pi rounded to 2 decimals: {pi:.2f}")
print(f"Pi rounded to 4 decimals: {pi:.4f}")

# 6. Using expressions
print(f"Uppercase name: {name.upper()}")
print(f"Is your age over 18? {age > 18}")
