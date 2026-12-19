#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 1, Q.No. 1.2

import re

# Accept paragraph and password
paragraph = input("Enter a paragraph: ")
password = input("Enter password: ")

# Word and sentence count
words = paragraph.split()
sentences = sum(paragraph.count(x) for x in ".!?")

print("\n===== PARAGRAPH REPORT =====")
print("Word Count:", len(words))
print("Sentence Count:", sentences)

# Character breakdown
upper = lower = digit = special = space = 0

for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    elif ch.isspace():
        space += 1
    else:
        special += 1

print("\nUppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digit)
print("Special Symbols:", special)
print("Spaces:", space)

# Palindrome words
palindrome = []

for word in words:
    clean = word.strip(".,!?;:").lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindrome.append(clean)

print("\nPalindrome Words:", palindrome)

# Reverse words
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# Mask email and phone
masked = re.sub(
    r'[\w.-]+@[\w.-]+\.\w+',
    '*****@*****.com', paragraph
)

masked = re.sub(
    r'\b\d{10}\b',
    '******' + '****',
    masked
)

print("\n\nMasked Preview:")
print(masked)

# Password security check
score = 0

print("\n===== PASSWORD REPORT =====")

if len(password) >= 10:
    print("Length: Passed")
    score += 1
else:
    print("Length: Failed")

if any(c.isupper() for c in password) and any(c.islower() for c in password):
    print("Mixed Case: Passed")
    score += 1
else:
    print("Mixed Case: Failed")

if any(c.isdigit() for c in password):
    print("Digit: Passed")
    score += 1
else:
    print("Digit: Failed")

if any(not c.isalnum() and not c.isspace() for c in password):
    print("Symbol: Passed")
    score += 1
else:
    print("Symbol: Failed")

if " " not in password:
    print("No Spaces: Passed")
    score += 1
else:
    print("No Spaces: Failed")

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")
