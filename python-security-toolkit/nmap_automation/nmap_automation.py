import ipaddress
import re
import subprocess

PORT_LINE = r"^(\d+)/(tcp|udp)[ \t]+(\S+)[ \t]+(\S+)[ \t]*(.*)$"


def check_target(target):
    """Allow only a real IP address (stops dangerous input)."""
    try:
        ipaddress.ip_address(target)
        return True
    except ValueError:
        return False


def run_nmap(target, ports="1-1024"):
    """Run nmap and return its text output (or None if it failed)."""
    command = ["nmap", "-sV", "-p", ports, target]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=180)
    except FileNotFoundError:
        print("nmap is not installed. Install it: sudo apt install nmap")
        return None
    except subprocess.TimeoutExpired:
        print("nmap took too long and was stopped.")
        return None

    if result.returncode != 0:
        print("nmap error:", result.stderr.strip())
        return None
    return result.stdout


def parse_nmap(output):
    """Turn nmap text into a list of dicts, one per port line."""
    ports = []
    for match in re.finditer(PORT_LINE, output, re.MULTILINE):
        number, proto, state, service, version = match.groups()
        ports.append({
            "port": int(number),
            "protocol": proto,
            "state": state,
            "service": service,
            "version": version.strip(),
        })
    return ports


def show_report(ports):
    open_ports = [p for p in ports if p["state"] == "open"]
    print("Open ports found:", len(open_ports))
    for p in open_ports:
        line = str(p["port"]) + "/" + p["protocol"] + "  " + p["service"]
        if p["version"]:
            line += "  ->  " + p["version"]
        print(" ", line)


def main():
    target = input("Enter target IP: ").strip()
    if not check_target(target):
        print("That is not a valid IP address.")
        return

    print("Scanning", target, "... please wait")
    output = run_nmap(target)
    if output is None:
        return

    ports = parse_nmap(output)
    show_report(ports)

    with open("nmap_report.txt", "w", encoding="utf-8") as f:
        f.write(output)
    print("Full nmap output saved to nmap_report.txt")


if __name__ == "__main__":
    main()
