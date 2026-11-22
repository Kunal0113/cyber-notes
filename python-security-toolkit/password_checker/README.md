# Password Strength Checker

A command-line tool that rates a password's strength and explains
exactly why, using rules for length, character variety, common
passwords (including simple leetspeak), and predictable patterns.

## Features

- Scores length (longer is better, up to a point)
- Checks for lowercase, uppercase, numbers, and symbols
- Catches common passwords, including simple leetspeak swaps
  (`P@ssw0rd` → `password`)
- Flags repeated characters (`aaa`) and years (`2026`)
- Hides your typing while you type (`getpass`) — never use your
  real password to test this, only throwaway examples

## Requirements

- Python 3.6+, standard library only (`re`, `getpass`)

## Usage

```bash
python3 password_checker.py
```

## Example output

```text
Enter a Password:
Rating: VERY STRONG (score 6/7)
 - Good length (12).
```

Testing a few other examples:

| Password | Rating |
|---|---|
| `abc` | WEAK |
| `password` | VERY WEAK |
| `P@ssw0rd` | VERY WEAK (leetspeak is caught) |
| `Summer2026!` | MEDIUM (contains a year) |
| `Tr7#mQ9!xLp2` | VERY STRONG |

## Limitations

This is a learning project, not a production-grade checker:

- Only knows the common passwords/words I added to the list, not a
  real breached-password database
- Doesn't know anything about *you* specifically (your name, your
  pet's name, etc.)
- A rule-based score isn't the same as true randomness/entropy — a
  long random passphrase can be stronger than a short "complex"
  password even if this script doesn't rate it that way

Real-world guidance (NIST SP 800-63B) favours length and checking
against breached-password lists over forced complexity rules.

## What I learned

Regex character classes for detecting character types, `str.translate`
and `str.maketrans` for undoing simple leetspeak, `getpass` for hidden
input, and why complexity rules alone don't make a password safe.
