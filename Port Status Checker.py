import socket
import sys


def get_ports_to_scan(port_input: str) -> list[int]:
  port_input = port_input.strip()

  if "-" in port_input:
    parts = port_input.split("-")
    if len(parts) != 2:
      raise ValueError(
          "Invalid range format. Please use 'start-end' (e.g., 20-25)."
      )

    start_port = int(parts[0])
    end_port = int(parts[1])

    if start_port < 1 or end_port > 65535 or start_port > end_port:
      raise ValueError(
          "Ports must be between 1 and 65535, with start <= end."
      )

    if (end_port - start_port + 1) > 100:
      raise ValueError(
          "Port range is too large. Please enter at most 100 ports."
      )

    return list(range(start_port, end_port + 1))

  port = int(port_input)
  if port < 1 or port > 65535:
    raise ValueError("Port number must be between 1 and 65535.")
  return [port]


def scan_port(ip_address: str, port: int) -> str:
  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.settimeout(1.0)
    result = sock.connect_ex((ip_address, port))
    return "Open" if result == 0 else "Closed"


def main():
  print("=" * 55)
  print("Python TCP Port Status Checker")
  print("Authorized Targets Only: 127.0.0.1 or scanme.nmap.org")
  print("=" * 55)

  target_host = input(
      "\nEnter host to scan (e.g., 127.0.0.1 or scanme.nmap.org): "
  ).strip()
  if not target_host:
    print("Error: Hostname or IP address cannot be empty.")
    sys.exit(1)

  try:
    target_ip = socket.gethostbyname(target_host)
  except socket.gaierror:
    print(f"\nError: Unable to resolve hostname '{target_host}'.")
    print("Please check the spelling or your internet connection.")
    sys.exit(1)

  port_input = input(
      "Enter a single port (e.g., 8000) or range (e.g., 20-25, max 100): "
  )
  try:
    ports = get_ports_to_scan(port_input)
  except ValueError as err:
    print(f"\nInput Error: {err}")
    sys.exit(1)

  print(f"\nScanning {target_host} ({target_ip})...\n")

  for port in ports:
    status = scan_port(target_ip, port)
    print(f"Port {port:<5} : {status}")

  print("\n" + "-" * 55)
  print("Common Port Reference:")
  print(
      "  * Port 22  (SSH)   : Secure remote login and command-line"
      " administration."
  )
  print("  * Port 80  (HTTP)  : Standard unencrypted web traffic.")
  print("  * Port 443 (HTTPS) : Encrypted, secure web traffic (TLS/SSL).")
  print("-" * 55)


if __name__ == "__main__":
  main()
