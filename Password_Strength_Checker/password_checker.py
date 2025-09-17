import re

def check_password_strength(password):
    """Check password strength and return score and feedback"""
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 2
    else:
        feedback.append("Password should be at least 8 characters long")
    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")
    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")
    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers")
    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special characters (!@#$%^&*)")

    if score >= 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, score, feedback

def main():
    print("=== Password Strength Checker ===")
    password = input("Enter your password: ")
    strength, score, feedback = check_password_strength(password)
    print(f"\nPassword Strength: {strength}")
    print(f"Score: {score}/6")
    if feedback:
        print("\nSuggestions for improvement:")
        for suggestion in feedback:
            print(f"- {suggestion}")
    else:
        print("\nGreat! Your password is strong.")

if __name__ == "__main__":
    main()
  
