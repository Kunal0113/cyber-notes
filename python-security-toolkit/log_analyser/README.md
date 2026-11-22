# Apache Access Log Analyser

Reads an Apache-style access log, counts requests and errors, and
flags IP addresses that look like scanners (many 404s) or
brute-force attempts (many 401s).

## Features

- Parses each log line with regex into IP, time, method, path, and status
- Skips malformed lines instead of crashing, and reports how many were skipped
- Counts total requests and total 404 errors
- Shows the top 5 most active IPs overall
- Shows the top IPs causing 404 errors, flagging any with 5+ as `SUSPICIOUS`
- Saves a short summary to `analysis_report.txt`

## Requirements

- Python 3.6+, standard library only (`re`)

## Usage

```bash
python3 log_analyser.py
```

It reads `access.log` in the same folder (included as sample data —
a synthetic log with a scanner and a brute-force login mixed in with
normal traffic).

## Example output

```text
Total requests: 39 | Bad lines skipped: 0

Total 404 errors: 11

Top 5 IPs (all requests):
  192.168.1.22 -> 10
  192.168.1.10 -> 9
  203.0.113.7 -> 9
  198.51.100.23 -> 5
  172.16.5.9 -> 4

Top IPs causing 404:
  203.0.113.7 -> 9   <-- SUSPICIOUS

Most requested missing pages:
  /old-page.html -> 1
  /favicon.ico -> 1
  /admin -> 1

Saved to analysis_report.txt
```

In this sample log, `203.0.113.7` is a scanner hunting for hidden
pages (`/admin`, `/.env`, `/backup.zip`, ...), and `198.51.100.23`
sends repeated failed `POST /login` requests followed by a success —
a brute-force login that worked.

## Limitations

- The log line format is hard-coded to the standard Apache combined
  log format; a different format needs a different regex.
- "5+ 404s" and "3+ 401s" are simple fixed thresholds, not a
  statistical anomaly detection.

## What I learned

Parsing structured text with regex and named groups, skipping bad
input instead of crashing, and counting/sorting with dictionaries to
turn raw log lines into a short, readable security summary.
