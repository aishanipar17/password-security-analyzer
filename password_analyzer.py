import re
from getpass import getpass

password = getpass("Enter a test password: ")

score = 0

checks = {
    "At least 12 characters": len(password) >= 12,
    "Uppercase letters": bool(re.search(r"[A-Z]", password)),
    "Lowercase letters": bool(re.search(r"[a-z]", password)),
    "Numbers": bool(re.search(r"[0-9]", password)),
    "Special characters": bool(re.search(r"[^a-zA-Z0-9]", password))
}

for requirement, passed in checks.items():
    if passed:
        score += 1
        print(f"PASS: {requirement}")
    else:
        print(f"FAIL: {requirement}")

print(f"\nSecurity Score: {score}/5")

if score <= 2:
    print("Password Strength: Weak")
elif score <= 4:
    print("Password Strength: Moderate")
else:
    print("Password Strength: Strong")
