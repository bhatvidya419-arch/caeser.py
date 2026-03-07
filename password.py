import re

def check_password_strength(password):
    # Criteria definitions
    length_error = len(password) < 12
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[ !@#$%^&*(),.?\":{}|<>]", password) is None

    # Aggregate missing criteria
    errors = {
        "Length (12+ chars)": length_error,
        "Numbers": digit_error,
        "Uppercase letters": uppercase_error,
        "Lowercase letters": lowercase_error,
        "Special characters": symbol_error,
    }
    
    missing = [k for k, v in errors.items() if v]

    # Determine Strength Rating
    score = 5 - len(missing)
    
    if score <= 2:
        rating = "WEAK 🔴"
    elif score <= 4:
        rating = "MODERATE 🟡"
    else:
        rating = "STRONG 🟢"

    # Provide Feedback
    print(f"Password Rating: {rating}")
    if missing:
        print("To improve, add:")
        for item in missing:
            print(f" - {item}")
    else:
        print("Great job! Your password meets all security criteria.")

# Example Usage
user_input = input("Enter password to test: ")
check_password_strength(user_input)
