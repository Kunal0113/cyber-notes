# 🗺️ Nmap Cheat Sheet

A quick-reference cheat sheet for Nmap, built while completing Nmap week of my self-directed cybersecurity roadmap. Practiced on `scanme.nmap.org` and a local Metasploitable 2 VM (host-only lab network).

> ⚠️ Only scan systems you own or have explicit permission to test.

---

## 🔍 Scan Types & Core Flags

| Flag | Name | What it does | Needs sudo? |
|------|------|---------------|--------------|
| `-sS` | SYN scan | Sends SYN only, never completes handshake. Fast, default when root. | ✅ |
| `-sT` | Connect scan | Full TCP handshake. Used automatically without sudo. | ❌ |
| `-sV` | Version detection | Finds the software + version behind each open port. | ❌ |
| `-sC` | Default scripts | Runs Nmap's safe default NSE scripts (banners, titles, anon login, etc.). | ❌ |
| `-O` | OS detection | Guesses the target's operating system from TCP/IP fingerprint. | ✅ |
| `-A` | Aggressive | Shortcut for `-sV -sC -O` + traceroute. | ✅ |
| `-sn` | Ping scan only | Just checks which hosts are alive, no port scan. | ❌ |

```bash
sudo nmap -sS -sV -sC -O 192.168.56.101
```

---

## 🎯 Port Selection

| Flag | Meaning |
|------|---------|
| `-p 22,80,443` | Scan only these specific ports |
| `-p 1-1000` | Scan a port range |
| `-p-` | Scan **all** 65535 ports (default scan only checks top 1000!) |

---

## 💾 Output Formats

| Flag | Format | Best for |
|------|--------|----------|
| `-oN file.txt` | Normal | Humans reading on screen |
| `-oX file.xml` | XML | Parsing with Python / other programs |
| `-oG file.gnmap` | Greppable | Quick `grep` searches (old/deprecated) |
| `-oA basename` | All of the above | Saves `.nmap`, `.xml`, `.gnmap` together |

```bash
sudo nmap -sV -oA scan_results 192.168.56.101
```

---

## 📜 NSE Script Categories

| Category | Purpose | Safe to run on live targets? |
|----------|---------|-------------------------------|
| `default` | Basic safe info (same as `-sC`) | ✅ |
| `auth` | Checks authentication issues (anon login, guest access) | ⚠️ Lab only |
| `vuln` | Checks for known vulnerabilities (CVE-tagged results) | ⚠️ Lab only |
| `safe` | Won't harm the target | ✅ |
| `intrusive` | Can use heavy resources / crash services | ❌ Never without permission |
| `brute` | Tries many passwords | ❌ Never without permission |
| `exploit` | Actually attacks the vulnerability | ❌ Never without permission |

```bash
sudo nmap -sV --script vuln 192.168.56.101
nmap --script-help ftp-anon      # read what one script does
```

**Reading results:**
- `VULNERABLE` → confirmed issue found
- `LIKELY VULNERABLE` → probable, needs manual verification
- Always check the listed **CVE** before reporting

---

## 🥷 Scan Evasion

| Flag | Technique | What it does |
|------|-----------|----------------|
| `-f` / `-ff` | Fragmentation | Splits TCP header into 8-byte (or 16-byte) fragments |
| `--scan-delay 2s` | Delay | Waits between probes to avoid speed-based detection |
| `-T0` – `-T5` | Timing templates | T0 = paranoid/slowest, T5 = insane/fastest |
| `-D RND:5` | Decoys | Mixes real scan with 5 random fake source IPs |
| `-D ip1,ip2,ME` | Decoys (manual) | Specify exact decoy IPs; `ME` = your real position |

```bash
sudo nmap -f -T1 --scan-delay 3s -D RND:5 -sS 192.168.56.101
```

⚠️ Modern IDS/firewalls reassemble fragments and correlate logs, so evasion raises the **cost** of detection — it doesn't guarantee invisibility. Decoys don't help on a local network because ARP host-discovery always reveals the real MAC/IP.

---

## 🖥️ Host Discovery

| Flag | Meaning |
|------|---------|
| `-sn` | Ping scan only, no ports |
| `-Pn` | Skip host discovery, treat host as up |
| `sudo nmap -sn 192.168.56.0/24` | Find live hosts on a subnet |

---

## 📊 Common Ports Seen in Practice

| Port | Service | Note |
|------|---------|------|
| 21 | FTP | Plain text; check for anonymous login |
| 22 | SSH | Encrypted remote login |
| 23 | Telnet | Plain text — unsafe |
| 25 | SMTP | Mail; check for `VRFY` enabled |
| 53 | DNS | Name resolution |
| 80 / 443 | HTTP / HTTPS | Web |
| 139 / 445 | SMB | Windows-style file sharing |
| 3306 | MySQL | Database, should rarely be exposed |
| 3389 | RDP | Windows remote desktop |
| 5900 | VNC | Remote desktop |

---

## 🧪 Example Full Workflow

```bash
# 1. Find live hosts
sudo nmap -sn 192.168.56.0/24

# 2. Full version + script scan, all ports, saved in all formats
sudo nmap -sV -sC -p- -oA full_scan 192.168.56.101

# 3. Check for known vulnerabilities
sudo nmap -sV --script vuln -oN vuln_scan.txt 192.168.56.101

---

## 📚 Notes

- Built while working through TryHackMe's **Nmap** room and a Metasploitable 2 lab VM.
- Related scripts: [`parse_nmap.py`](./parse_nmap.py) — parses Nmap XML output into a markdown table.
