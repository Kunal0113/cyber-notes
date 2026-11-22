# Python Security Toolkit

A collection of small Python command-line tools I built while learning
cybersecurity. Each tool lives in its own folder with its own README,
sample data, and usage instructions.

> ⚠️ **Legal notice:** these tools are for learning and for testing systems
> you own or have written permission to test. Do not scan, crack passwords
> on, or probe systems that are not yours.

## Tools

| Tool | What it does | Folder |
|---|---|---|
| 🔎 IOC Extractor | Pulls IP addresses, URLs, and emails out of a text file using regex | [`ioc_extractor/`](ioc_extractor/) |
| 🤖 Nmap Automation | Runs an Nmap scan from Python and parses the results | [`nmap_automation/`](nmap_automation/) |
| 🔐 Password Checker | Rates password strength (length, character types, common words, patterns) | [`password_checker/`](password_checker/) |
| 📊 Log Analyser | Reads an Apache access log, counts 404s, and flags suspicious IPs | [`log_analyser/`](log_analyser/) |
| 🔑 Hash Cracker | Hashes passwords, verifies them, and cracks weak MD5 hashes with a wordlist | [`hash_cracker/`](hash_cracker/) |

## Requirements

- Python 3.6+
- `nmap_automation` needs the `nmap` command-line tool installed
- `log_analyser`, `password_checker` and `hash_cracker` use only the Python standard library
- `ioc_extractor` uses only the Python standard library

## How to run any tool

```bash
cd <tool-folder>
python3 <script-name>.py
```

See each folder's own README for exact usage and example output.

## About this project

Built while working through a self-directed, beginner-to-job-ready
cybersecurity learning path (Python for security, Weeks 1-2). Each tool
connects Python basics (functions, regex, file I/O, `subprocess`,
`hashlib`) to a real security task: IOC extraction, automated recon,
password auditing, log analysis, and password cracking for
defensive awareness.

## License

Add a license of your choice (for example MIT) before sharing this
project widely.
