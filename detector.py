import re
from collections import defaultdict

THRESHOLD = 5
LOG_FILE = "ssh_logs.txt"
import re
import sys
from collections import defaultdict

# -----------------------------
# Configuration
# -----------------------------
DEFAULT_THRESHOLD = 5
LOG_FILE = "ssh_logs.txt"

# -----------------------------
# Threshold Handling
# -----------------------------
try:
    if len(sys.argv) > 1:
        THRESHOLD = int(sys.argv[1])
    else:
        THRESHOLD = DEFAULT_THRESHOLD
except ValueError:
    print("Threshold must be a number.")
    sys.exit(1)

# -----------------------------
# Detection Logic
# -----------------------------
failed_attempts = defaultdict(int)

pattern = r'Failed password.*from ([\d\.]+)'

try:
    with open(LOG_FILE, "r") as file:
        for line in file:
            match = re.search(pattern, line)
            if match:
                ip = match.group(1)
                failed_attempts[ip] += 1
except FileNotFoundError:
    print(f"Log file '{LOG_FILE}' not found.")
    sys.exit(1)

# -----------------------------
# Report Generation
# -----------------------------
print("\n===================================")
print("   SSH Brute Force Detection Report")
print("===================================\n")

if not failed_attempts:
    print("No failed login attempts detected.\n")
else:
    for ip, count in failed_attempts.items():
        if count >= THRESHOLD:
            print(f"[ALERT] {ip} → {count} failed attempts (Brute-force suspected)")
        else:
            print(f"[INFO]  {ip} → {count} failed attempts")

# -----------------------------
# Summary
# -----------------------------
total_attempts = sum(failed_attempts.values())
unique_ips = len(failed_attempts)

print("\n----------- Summary -----------")
print(f"Total Failed Attempts : {total_attempts}")
print(f"Unique IP Addresses   : {unique_ips}")
print(f"Detection Threshold   : {THRESHOLD}")
print("--------------------------------\n")
