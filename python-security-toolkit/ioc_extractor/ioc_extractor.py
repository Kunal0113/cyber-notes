import re

IP_PATTERN = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
URL_PATTERN = r"https?://[^\s)]+"
EMAIL_PATTERN = r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"


def read_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()


def is_valid_ip(ip):
    for part in ip.split("."):
        if int(part) > 255:
            return False
    return True


def find_ips(text):
    found = re.findall(IP_PATTERN, text)
    return [ip for ip in found if is_valid_ip(ip)]


def find_urls(text):
    return [u.rstrip(".,;") for u in re.findall(URL_PATTERN, text)]


def count_items(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


text = read_file("sample_text.txt")

ips = find_ips(text)
urls = find_urls(text)

print("IP addresses found:", len(ips))
for ip, n in sorted(count_items(ips).items(), key=lambda x: x[1], reverse=True):
    print(" ", ip, "seen", n, "time(s)")

print("\nURLs found:", len(urls))
for u in urls:
    print(" ", u)

print("\nEmails found:")
for e in sorted(set(re.findall(EMAIL_PATTERN, text))):
    print(" ", e)

with open("extracted_report.txt", "w", encoding="utf-8") as f:
    f.write("IPs:\n")
    for ip in sorted(set(ips)):
        f.write(ip + "\n")
    f.write("\nURLs:\n")
    for u in urls:
        f.write(u + "\n")
print("\nSaved to extracted_report.txt")
