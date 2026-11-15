"""Basic TCP port scanner.

Scans a range of TCP ports on a target host and prints the open ones,
with the service name that normally uses each port.

Only scan systems you own or have written permission to test.
"""

import socket
import time


def scan_port(target, port, timeout=0.5):
    """Return True if the TCP port is open, False otherwise."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((target, port))  # 0 means the connection worked
        s.close()
        return result == 0
    except OSError:
        return False


def get_service(port):
    """Return the usual service name for a port, or 'unknown'."""
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


def scan_range(target, start, end):
    """Scan ports start..end (inclusive) and return a list of open ports."""
    open_ports = []
    for port in range(start, end + 1):  # +1 because range() stops before the end
        if scan_port(target, port):
            open_ports.append(port)
            print("Port", port, "Open ->", get_service(port))
    return open_ports


def ask_port(message, default):
    """Ask for a port number. Press Enter to use the default."""
    while True:
        text = input(message).strip()
        if text == "":
            return default
        if text.isdigit() and 1 <= int(text) <= 65535:
            return int(text)
        print("Please enter a number between 1 and 65535.")


def main():
    target = input("Enter target IP: ").strip()
    start = ask_port("Start port (Enter = 1): ", 1)
    end = ask_port("End port (Enter = 1024): ", 1024)

    if start > end:
        print("Start port must not be bigger than end port.")
        return

    try:
        socket.gethostbyname(target)
    except socket.gaierror:
        print("Could not resolve that target. Check the IP or hostname.")
        return

    print("Scanning", target, "ports", str(start) + "-" + str(end) + "...")
    start_time = time.time()

    open_ports = scan_range(target, start, end)

    elapsed = time.time() - start_time
    print("\n Scan complete in", round(elapsed, 2), "seconds")
    print("Open ports found:", open_ports)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nScan stopped by user.")
