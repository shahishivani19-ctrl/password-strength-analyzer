import re

password = input("Enter Password: ")

score = 0

if len(password) >= 8:
    score += 1

if re.search("[A-Z]", password):
    score += 1

if re.search("[a-z]", password):
    score += 1

if re.search("[0-9]", password):
    score += 1

if re.search("[@#$%^&*!]", password):
    score += 1

print("\nPassword Analysis")
print("------------------")

if score <= 2:
    print("Strength: Weak Password")

elif score <= 4:
    print("Strength: Medium Password")

else:
    print("Strength: Strong Password")
