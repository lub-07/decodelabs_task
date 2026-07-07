"""
Password Strength Checker
--------------------------------------------------
DecodeLabs Industrial Training Kit - Project 1
Track: Defensive Logic / Junior Analyst

Evaluates a password's strength using:
  1. Length verification
  2. Character variety (upper, lower, digit, symbol)
  3. A check against known leaked/common passwords (bonus)
  4. Feedback suggestions for improvement (bonus)
"""

import string

# A small sample list of commonly leaked / weak passwords.
# In a real system this would be backed by a much larger breach database.
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "password1", "111111", "123123", "letmein", "welcome",
    "admin", "iloveyou", "monkey", "dragon", "football",
    "passw0rd", "qwerty123", "1q2w3e4r",
}

SYMBOLS = string.punctuation  # !@#$%^&*()... etc.


# ---------- Individual checks (kept small + readable) ----------

def check_length(password, minimum=8):
    """True if the password meets the minimum length requirement."""
    return len(password) >= minimum


def has_uppercase(password):
    return any(char.isupper() for char in password)


def has_lowercase(password):
    return any(char.islower() for char in password)


def has_digit(password):
    return any(char.isdigit() for char in password)


def has_symbol(password):
    return any(char in SYMBOLS for char in password)


def is_common_password(password):
    """Bonus: reject anything found in the leaked-password list."""
    return password.lower() in COMMON_PASSWORDS


# ---------- Main evaluation logic ----------

def evaluate_password(password):
    """
    Returns a dict:
      score    -> int, how many criteria were met
      label    -> "Weak" / "Medium" / "Strong"
      feedback -> list of suggestions to improve the password
    """
    # A leaked/common password is automatically weak, no matter what else it has.
    if is_common_password(password):
        return {
            "score": 0,
            "label": "Weak",
            "feedback": [
                "This password appears in known leaked password lists. "
                "Choose something unique that isn't a common word or pattern."
            ],
        }

    score = 0
    feedback = []

    if check_length(password):
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if has_uppercase(password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    if has_lowercase(password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    if has_digit(password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    if has_symbol(password):
        score += 1
    else:
        feedback.append("Add at least one symbol (e.g. ! @ # $ %).")

    # Bonus point for going well beyond the minimum length.
    if len(password) >= 12:
        score += 1

    if score <= 2:
        label = "Weak"
    elif score <= 4:
        label = "Medium"
    else:
        label = "Strong"

    return {"score": score, "label": label, "feedback": feedback}


def display_result(password, result):
    """Pretty-print the strength result to the console."""
    print("\n" + "=" * 42)
    print(f"Password checked : {'*' * len(password)}")
    print(f"Strength result  : {result['label']}  (score {result['score']}/6)")
    if result["feedback"]:
        print("Suggestions:")
        for tip in result["feedback"]:
            print(f"  - {tip}")
    else:
        print("This password meets every check. Nice work!")
    print("=" * 42)


def main():
    print("Password Strength Checker - DecodeLabs Project 1")
    print("Type 'quit' at any time to exit.\n")

    while True:
        password = input("Enter a password to check: ")
        if password.lower() == "quit":
            print("Goodbye!")
            break
        if not password:
            print("Please enter a non-empty password.")
            continue

        result = evaluate_password(password)
        display_result(password, result)


if __name__ == "__main__":
    main()
