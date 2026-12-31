print("================================")
print("   PASSWORD STRENGTH CHECKER")
print("================================")
password = input("Enter your password: ")
if not password:
    print("Error: Password cannot be empty!")
    raise SystemExit
print("Password length:", len(password))
has_uppercase = any(char.isupper() for char in password)
has_lowercase = any(char.islower() for char in password)
print("Contains uppercase:", has_uppercase)
print("Contains lowercase:", has_lowercase)
has_digit = any(char.isdigit() for char in password)
has_special = any(not char.isalnum() for char in password)
print("Contains numbers:", has_digit)
print("Contains special characters:", has_special)
score = 0
if len(password) >= 8:
    score += 1
if has_uppercase:
    score += 1
if has_lowercase:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 1
print("\nPassword Score:", score, "/ 5")
if score <= 2:
    print("Password Strength: Weak")
    print("Recommendation: Use a longer and more varied password.")
elif score <= 4:
    print("Password Strength: Medium")
    print("Recommendation: Add more character variety.")
else:
    print("Password Strength: Strong")
    print("Good! All five basic checks passed.")