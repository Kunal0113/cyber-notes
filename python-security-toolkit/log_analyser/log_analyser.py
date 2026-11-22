import re

LOG_LINE = r'^(\S+) \S+ \S+ \[([^\]]+)\] "(\S+) (\S+) [^"]*" (\d{3}) (\S+)'


def parse_line(line):
    """Turn one log line into a dict. Return None if the line is not valid."""
    match = re.match(LOG_LINE, line)
    if match is None:
        return None
    ip, time, method, path, status, size = match.groups()
    return {
        "ip": ip,
        "time": time,
        "method": method,
        "path": path,
        "status": int(status),
    }


def read_log(filename):
    entries = []
    bad_lines = 0
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip() == "":
                continue
            entry = parse_line(line)
            if entry is None:
                bad_lines += 1
            else:
                entries.append(entry)
    return entries, bad_lines


def count_by(entries, key):
    counts = {}
    for entry in entries:
        value = entry[key]
        counts[value] = counts.get(value, 0) + 1
    return counts


def top_items(counts, n=5):
    ordered = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    return ordered[:n]


def main():
    entries, bad_lines = read_log("access.log")
    print("Total requests:", len(entries), "| Bad lines skipped:", bad_lines)

    errors_404 = [e for e in entries if e["status"] == 404]
    print("\nTotal 404 errors:", len(errors_404))

    print("\nTop 5 IPs (all requests):")
    for ip, n in top_items(count_by(entries, "ip")):
        print(" ", ip, "->", n)

    print("\nTop IPs causing 404:")
    for ip, n in top_items(count_by(errors_404, "ip")):
        flag = "  <-- SUSPICIOUS" if n >= 5 else ""
        print(" ", ip, "->", n, flag)

    print("\nMost requested missing pages:")
    for path, n in top_items(count_by(errors_404, "path"), 3):
        print(" ", path, "->", n)

    with open("analysis_report.txt", "w", encoding="utf-8") as f:
        f.write("Total requests: " + str(len(entries)) + "\n")
        f.write("Total 404 errors: " + str(len(errors_404)) + "\n")
        f.write("\nTop IPs:\n")
        for ip, n in top_items(count_by(entries, "ip")):
            f.write(ip + " " + str(n) + "\n")
    print("\nSaved to analysis_report.txt")


if __name__ == "__main__":
    main()
