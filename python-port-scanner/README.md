# Basic TCP Port Scanner

A small TCP port scanner written in pure Python (standard library only). It tries to connect to every port in a range on a target host and prints the ones that accept a connection, together with the service normally used on that port.

I built it while learning Python for cybersecurity. It is meant for learning how port scanning works, not as a replacement for [Nmap](https://nmap.org/).

> ⚠️ **Legal notice:** only scan systems you own or have **written permission** to test (for example your own computer or a lab VM). Scanning other systems without permission can be illegal.

## Features

- Scans any TCP port range from 1 to 65535 (default: 1 to 1024)
- Shows the usual service name for each open port (`ftp`, `ssh`, `http`, ...)
- Prints how long the scan took
- Checks the input (bad port numbers, start bigger than end, unknown host)
- No external libraries needed
- Stop at any time with `Ctrl+C`

## Requirements

- Python 3.6 or newer
- Nothing to install (uses only the built-in `socket` and `time` modules)

## Usage

1. Run the scanner:

   ```bash
   python3 port_scanner.py
   ```

2. Answer the three prompts:

   | Prompt | Meaning |
   |---|---|
   | `Enter target IP` | The host to scan, for example `127.0.0.1` |
   | `Start port` | First port to scan (press Enter for `1`) |
   | `End port` | Last port to scan (press Enter for `1024`) |

## Example output

Scanning my own Linux VM, which was running FTP, SSH and Apache:

```text
Enter target IP: 127.0.0.1
Start port (Enter = 1): 1   
End port (Enter = 1024): 1024
Scanning 127.0.0.1 ports 1-1024...
Port 21 Open -> ftp
Port 22 Open -> ssh
Port 80 Open -> http

 Scan complete in 0.03 seconds
Open ports found: [21, 22, 80]
```

## How it works

For each port the script creates a new TCP socket and calls `connect_ex()`:

| Result of `connect_ex()` | Meaning |
|---|---|
| `0` | The connection worked, so the port is **open** |
| Any other number | The port is **closed** (refused) or **filtered** (no reply, usually a firewall) |

Each attempt waits at most 0.5 seconds, so a scan never hangs forever.

## Limitations

- TCP only (no UDP scanning)
- Scans one port at a time, so scanning a remote host behind a firewall can be slow
- Does not detect service versions (the service name only comes from the port number)

## Ideas for improvement

- [ ] Use command-line arguments (`argparse`) instead of prompts
- [ ] Scan faster with threads
- [ ] Grab the banner of each open port
- [ ] Save results to a file

## What I learned

Python sockets, `try/except`, functions, loops, input validation, and the difference between open, closed and filtered ports.