# Python TCP Port Status Checker

A beginner-friendly cybersecurity command-line tool written in Python using the built-in `socket` library to check whether TCP ports on a target host are **Open** or **Closed**.

> **Reference:** Inspired by beginner Python port-scanning concepts ([Student Cyber Security Project | Build a Python Port Scanner](https://www.youtube.com/watch?v=fhn9-PQBN7g)), adapted to use Python's native `socket` module with zero third-party dependencies.

## Legal & Permission Notice
**This tool may only be used on systems you own (such as `127.0.0.1`) or systems you have explicit permission to test (such as `scanme.nmap.org`).** Do not scan external networks, servers, or devices without authorization.

## How to Run

1. Ensure **Python 3** is installed on your machine.
2. Clone or download this repository.
3. Open a terminal in the project folder and run:
   ```bash
   python "Port Status Checker.py"
   ```
4. Enter a target host (`127.0.0.1` or `scanme.nmap.org`) and a single port (`8000`) or a port range up to 100 ports (`20-25`).

## Verifying Locally (Port 8000 Test)

1. Start a local Python web server in a terminal:
   ```bash
   python -m http.server 8000
   ```
2. In a second terminal, run `python "Port Status Checker.py"` with host `127.0.0.1` and port `8000` — the output reports **Open**.
3. Stop the local server in the first terminal using `Ctrl + C`.
4. Run `python "Port Status Checker.py"` again with `127.0.0.1` and port `8000` — the output reports **Closed**.

## Sample Output

### 1. Scanning `scanme.nmap.org` (Ports 20-25)
```text
=======================================================
Python TCP Port Status Checker
Authorized Targets Only: 127.0.0.1 or scanme.nmap.org
=======================================================

Enter host to scan (e.g., 127.0.0.1 or scanme.nmap.org): scanme.nmap.org
Enter a single port (e.g., 8000) or range (e.g., 20-25, max 100): 20-25

Scanning scanme.nmap.org (45.33.32.156)...

Port 20    : Closed
Port 21    : Closed
Port 22    : Open
Port 23    : Closed
Port 24    : Closed
Port 25    : Closed

-------------------------------------------------------
Common Port Reference:
  * Port 22  (SSH)   : Secure remote login and command-line administration.
  * Port 80  (HTTP)  : Standard unencrypted web traffic.
  * Port 443 (HTTPS) : Encrypted, secure web traffic (TLS/SSL).
-------------------------------------------------------
```

### 2. Invalid Hostname Handling
```text
Enter host to scan (e.g., 127.0.0.1 or scanme.nmap.org): invalid.test.host

Error: Unable to resolve hostname 'invalid.test.host'.
Please check the spelling or your internet connection.
```

## Common Ports Explained
* **Port 22 (SSH):** Secure Shell — typically used for encrypted remote server access and secure file transfers.
* **Port 80 (HTTP):** Hypertext Transfer Protocol — typically used for unencrypted web pages and web traffic.
* **Port 443 (HTTPS):** HTTP Secure — typically used for encrypted web browsing protected by SSL/TLS certificates.
