
def password_strength_checker(password):

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for char in password:

        if char.isupper():
            has_upper = True

        elif char.islower():
            has_lower = True

        elif char.isdigit():
            has_digit = True

        else:
            has_special = True

    score = 0

    if len(password) >= 8:
        score += 1

    if has_upper:
        score += 1

    if has_lower:
        score += 1

    if has_digit:
        score += 1

    if has_special:
        score += 1

    if score <= 2:
        return "Weak Password"

    elif score <= 4:
        return "Medium Password"

    else:
        return "Strong Password"


password = input("Enter Your Password: ")

result = password_strength_checker(password)

print("Password Strength:", result)
