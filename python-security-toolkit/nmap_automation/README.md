# Nmap Automation

Runs an Nmap scan from Python using `subprocess`, then parses the
text output into a clean list of open ports with their service and
version.

> ⚠️ **Legal notice:** only scan systems you own or have written
> permission to test (e.g. `127.0.0.1` or your own lab VM).

## Features

- Validates the target is a real IP address before scanning (blocks
  command injection — the target is never passed through a shell)
- Runs `nmap -sV` and captures its output
- Handles nmap missing, the scan timing out, or nmap returning an error
- Parses the port table into a list of `{port, protocol, state,
  service, version}` dictionaries
- Prints only the open ports
- Saves the full raw nmap output to `nmap_report.txt`

## Requirements

- Python 3.6+, standard library only (`subprocess`, `re`, `ipaddress`)
- The `nmap` command-line tool must be installed:
  ```bash
  sudo apt install nmap
  ```

## Usage

```bash
python3 nmap_automation.py
```

You'll be asked for a target IP address.

## Example output

Scanning my own VM, which was running FTP, SSH and Apache:

```text
Enter target IP: 127.0.0.1
Scanning 127.0.0.1 ... please wait
Open ports found: 3
  21/tcp  ftp  ->  vsftpd 3.0.5
  22/tcp  ssh  ->  OpenSSH 9.2p1 Debian 2+deb12u3 (protocol 2.0)
  80/tcp  http  ->  Apache httpd 2.4.62 ((Debian))
Full nmap output saved to nmap_report.txt
```

## Security note

The command is always built as a **list** (`["nmap", "-sV", "-p",
ports, target]`), never as a single string passed through a shell.
Combined with `ipaddress.ip_address()` validation, this prevents
command injection through the target input (for example typing
`127.0.0.1; rm -rf /` is rejected before it ever reaches a shell).

## Limitations

- Parses nmap's plain-text output, which can change between nmap
  versions. A more robust version would use `-oX` (XML output) and
  parse that instead.
- Only reports TCP ports (whatever `-sV` scans by default).

## What I learned

Running external programs safely with `subprocess`, why `shell=True`
is dangerous, input validation with `ipaddress`, and parsing
multi-line text output with `re.finditer` + `re.MULTILINE`.
