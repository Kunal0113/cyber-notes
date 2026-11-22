# IOC Extractor

Pulls likely Indicators of Compromise (IOCs) — IP addresses, URLs, and
email addresses — out of a text file, using regular expressions.

I built this while learning the Python `re` module, to practice turning
a messy incident-report-style text into a clean, structured list.

## Features

- Extracts IP addresses and checks each one is actually valid (no part over 255)
- Extracts URLs (`http://` and `https://`) and trims trailing punctuation
- Extracts email addresses
- Counts how many times each IP appears
- Saves a clean report to `extracted_report.txt`

## Requirements

- Python 3.6+, standard library only (`re`)

## Usage

```bash
python3 ioc_extractor.py
```

It reads `sample_text.txt` in the same folder. To use your own file,
edit the filename in the script (or adapt it to take a command-line
argument).

## Example output

Running it on the included `sample_text.txt` (a fake incident report):

```text
IP addresses found: 7
  203.0.113.7 seen 2 time(s)
  198.51.100.23 seen 2 time(s)
  10.0.0.55 seen 1 time(s)
  192.168.1.10 seen 1 time(s)
  172.16.5.9 seen 1 time(s)

URLs found: 4
  http://login-secure.example.net/verify?user=admin
  https://www.example.org/reset-password
  http://malicious-site.test/payload.exe
  https://wiki.internal.local/security/policy

Emails found:
  admin@example.org
  security-alerts@example.com
  soc-team@example.com

Saved to extracted_report.txt
```

## How it works

- IPs are matched with `\b(?:\d{1,3}\.){3}\d{1,3}\b`, then each one is
  checked in Python (`int(part) > 255`) — regex only checks the
  *shape* of an IP, not whether the numbers are valid.
- URLs are matched with `https?://[^\s)]+`, then trailing punctuation
  (`.`, `,`, `;`) is stripped so a sentence's full stop doesn't get
  captured as part of the link.

## Limitations

- Does not handle "defanged" IOCs (e.g. `hxxp://evil[.]com`), which
  analysts sometimes use so links aren't clickable by accident.
- Only plain `http(s)://` URLs are matched.

## What I learned

The `re` module (`findall`, raw strings, character classes), and that
regex checks shape, not meaning — so validation still needs plain
Python logic afterwards.
