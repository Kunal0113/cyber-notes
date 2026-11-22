# Password Hashing & Cracking Demo

A small `hashlib` project: hash a file of passwords, verify a login
attempt against stored hashes, and crack a weak MD5 hash with a
wordlist (dictionary attack).

> ⚠️ **For learning only.** `users.txt` and `wordlist.txt` contain
> fake, throwaway passwords. Never put real passwords in a public
> repository.

## Features

- `hash_password()` — hashes text with MD5 or SHA-256
- `hash_user_file()` — reads `user:password` lines, writes `user:hash`
- `verify_password()` — checks a login attempt against a stored hash
- `crack_md5()` — tries every word in a wordlist against a target MD5
  hash (a dictionary attack)

## Requirements

- Python 3.6+, standard library only (`hashlib`)

## Usage

```bash
python3 hash_tool.py
```

## Example output

```text
Hashing users.txt with SHA-256 ...
admin:f52fbd32b2b3b86ff88ef6c490628285f482af15ddcb29541f94bcf526a3f6c7
kunal:4225da393aab7ffe9197f3d267959f0cb49132e2a1a0bcfc8b4753bec2e97f42
guest:5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8

Verifying a correct and a wrong password for 'admin':
 correct -> True
 wrong   -> False

Cracking MD5 hash: 2ab96390c7dbe3439de74d0c9b0b1767
Password found: hunter2
```

## Why MD5 is crackable here but shouldn't be used for real passwords

MD5 is **fast** — hundreds of thousands of hashes per second on an
ordinary computer — so an attacker with a large wordlist can test
huge numbers of guesses quickly. Real systems use a deliberately
**slow** algorithm (bcrypt or Argon2) plus a random **salt** per
user, so the same attack that cracks this demo in a fraction of a
second would take an attacker far longer against a properly hashed
password database.

## Limitations

- `crack_md5` only finds a password if it's an exact match in the
  wordlist (no rule mangling, no brute-forcing character by character).
- No salting is implemented in the main script (see "What I learned"
  for the concept and why it matters).

## What I learned

Hashing is one-way (you can't reverse it, only guess-and-compare),
the difference between hashing and encryption, why a dictionary
attack works, why MD5/SHA-256 are unsafe for password storage
without a slow algorithm, and how salting makes two identical
passwords produce different stored hashes.
