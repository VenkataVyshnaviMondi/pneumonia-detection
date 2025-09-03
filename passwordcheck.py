import re
def check_password_strength(password):
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[ !#$%&'()*+,-./[\\\]^_`{|}~" + r'"]', password) is None
    
    # Summary of errors
    errors = {
        'length_error': length_error,
        'digit_error': digit_error,
        'uppercase_error': uppercase_error,
        'lowercase_error': lowercase_error,
        'symbol_error': symbol_error
    }

    if all(not err for err in errors.values()):
        strength = "Strong"
    elif sum(errors.values()) == 1:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, errors

# Driver code
if __name__ == "__main__":
    pwd = input("Enter your password: ")
    strength, issues = check_password_strength(pwd)
    
    print(f"\nPassword Strength: {strength}")
    if strength != "Strong":
        print("Issues:")
        if issues['length_error']:
            print("- Password should be at least 8 characters long.")
        if issues['digit_error']:
            print("- Include at least one digit.")
        if issues['uppercase_error']:
            print("- Include at least one uppercase letter.")
        if issues['lowercase_error']:
            print("- Include at least one lowercase letter.")
        if issues['symbol_error']:
            print("- Include at least one special character.")