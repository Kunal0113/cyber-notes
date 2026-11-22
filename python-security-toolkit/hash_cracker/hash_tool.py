import hashlib


def hash_password(password, algorithm="sha256"):
    """Turn a password (text) into a hash (hex text), using the chosen algorithm."""
    data = password.encode()
    if algorithm == "md5":
        return hashlib.md5(data).hexdigest()
    if algorithm == "sha256":
        return hashlib.sha256(data).hexdigest()
    raise ValueError("Unknown algorithm: " + algorithm)


def hash_user_file(infile, outfile, algorithm="sha256"):
    """Read 'user:password' lines and write 'user:hash' lines."""
    with open(infile, "r", encoding="utf-8") as f_in, \
         open(outfile, "w", encoding="utf-8") as f_out:
        for line in f_in:
            line = line.strip()
            if line == "" or ":" not in line:
                continue
            user, password = line.split(":", 1)
            digest = hash_password(password, algorithm)
            f_out.write(user + ":" + digest + "\n")


def load_hashes(filename):
    """Read 'user:hash' lines into a dict {user: hash}."""
    hashes = {}
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "" or ":" not in line:
                continue
            user, digest = line.split(":", 1)
            hashes[user] = digest
    return hashes


def verify_password(user, attempt, hash_file, algorithm="sha256"):
    """Check whether 'attempt' matches the stored hash for this user."""
    hashes = load_hashes(hash_file)
    if user not in hashes:
        return False
    return hash_password(attempt, algorithm) == hashes[user]


def crack_md5(target_hash, wordlist_file):
    """Try every word in the wordlist. Return the word if its MD5 matches, else None."""
    with open(wordlist_file, "r", encoding="utf-8") as f:
        for line in f:
            word = line.strip()
            if word == "":
                continue
            if hashlib.md5(word.encode()).hexdigest() == target_hash:
                return word
    return None


def main():
    print("Hashing users.txt with SHA-256 ...")
    hash_user_file("users.txt", "hashed_users.txt")
    with open("hashed_users.txt") as f:
        print(f.read())

    print("Verifying a correct and a wrong password for 'admin':")
    print(" correct ->", verify_password("admin", "hunter2", "hashed_users.txt"))
    print(" wrong   ->", verify_password("admin", "wrongpass", "hashed_users.txt"))

    target = "2ab96390c7dbe3439de74d0c9b0b1767"
    print("\nCracking MD5 hash:", target)
    found = crack_md5(target, "wordlist.txt")
    if found:
        print("Password found:", found)
    else:
        print("Not found in wordlist.")


if __name__ == "__main__":
    main()
