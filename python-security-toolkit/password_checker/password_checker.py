import getpass
import re

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "123456789", "qwerty", "abc123",
    "letmein", "admin", "welcome", "iloveyou", "monkey", "dragon",
    "football", "login", "master", "sunshine", "princess", "passw0rd",
}

COMMON_WORDS = [
    "password", "admin", "welcome", "qwerty", "letmein", "login",
    "iloveyou", "monkey", "dragon", "football", "sunshine", "master",
]

SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789",
             "qwertyuiop", "asdfghjkl", "zxcvbnm"]

LEET = str.maketrans({"@": "a", "4": "a", "0": "o", "1": "l",
                      "!": "i", "3": "e", "$": "s", "5": "s", "7": "t"})


def check_length(pw):
    """Return (points, message)."""
    n = len(pw)
    if n < 8:
        return 0, "Too short (" + str(n) + "). Use at least 12 characters."
    if n < 12:
        return 1, "Okay length (" + str(n) + "), but 12+ is better."
    if n < 16:
        return 2, "Good length (" + str(n) + ")."
    return 3, "Great length (" + str(n) + ")."


def check_types(pw):
    """One point for each kind of character used."""
    kinds = {
        "lowercase letters": re.search(r"[a-z]", pw),
        "uppercase letters": re.search(r"[A-Z]", pw),
        "numbers": re.search(r"\d", pw),
        "symbols": re.search(r"[^A-Za-z0-9]", pw),
    }
    points = 0
    messages = []
    for name, found in kinds.items():
        if found:
            points += 1
        else:
            messages.append("Add " + name + ".")
    return points, messages


def check_common(pw):
    """Return (is_common_password, list_of_common_words_inside)."""
    clean = pw.lower().translate(LEET)
    exact = pw.lower() in COMMON_PASSWORDS or clean in COMMON_PASSWORDS
    inside = [w for w in COMMON_WORDS if w in clean]
    return exact, inside


def check_patterns(pw):
    """Find repeated characters and keyboard/number sequences."""
    problems = []
    if re.search(r"(.)\1{2,}", pw):
        problems.append("Repeated characters (like 'aaa' or '111').")

    if re.search(r"(19|20)\d{2}", pw):
        problems.append("Contains a year (very easy to guess).")

    lower = pw.lower()
    for seq in SEQUENCES:
        for i in range(len(seq) - 2):
            chunk = seq[i:i + 3]
            if chunk in lower or chunk[::-1] in lower:
                problems.append("Easy sequence found ('" + chunk + "').")
                return problems
    return problems


def rate_password(pw):
    """Return (rating, score, list_of_advice)."""
    advice = []

    length_points, length_msg = check_length(pw)
    type_points, type_msgs = check_types(pw)
    exact, words = check_common(pw)
    patterns = check_patterns(pw)

    score = length_points + type_points
    advice.append(length_msg)
    advice.extend(type_msgs)

    if exact:
        advice.append("This is one of the most common passwords in the world!")
        return "VERY WEAK", 0, advice

    if words:
        score -= 2
        advice.append("Contains common word(s): " + ", ".join(words) + ".")

    if patterns:
        score -= 1
        advice.extend(patterns)

    score = max(0, min(score, 7))

    if score <= 2:
        rating = "WEAK"
    elif score <= 4:
        rating = "MEDIUM"
    elif score <= 5:
        rating = "STRONG"
    else:
        rating = "VERY STRONG"
    return rating, score, advice


def main():
    print("Password Strength Checker (typing is hidden)")
    pw = getpass.getpass("Enter a password to test: ")
    if pw == "":
        print("You did not type anything.")
        return

    rating, score, advice = rate_password(pw)
    print("\nRating:", rating, "(score " + str(score) + "/7)")
    for line in advice:
        print(" -", line)


if __name__ == "__main__":
    main()
