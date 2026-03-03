# LogSentinel 🔐

A simple SSH brute-force detection tool built using Python and log analysis.

## Overview

LogSentinel reads SSH authentication logs and detects suspicious login activity.  
It groups failed login attempts by IP address and flags potential brute-force attacks based on a configurable threshold.

This project was built to understand how basic intrusion detection works in a SOC (Security Operations Center) environment.

## Features

- Parses SSH log files  
- Extracts IP addresses from failed login attempts  
- Counts failures per IP  
- Configurable detection threshold  
- Generates alert and summary output  

## Usage

Run with default threshold (5 attempts):
python3 detector.py

Run with custom threshold:
python3 detector.py 3


## How It Works

The script scans log entries, identifies failed password attempts using regex, aggregates them per IP address, and flags any IP that exceeds the defined threshold.

## Future Improvements

- Time-based detection (e.g., 5 attempts within 2 minutes)  
- Real-time log monitoring  
- JSON alert export  
- IPv6 support  

---

Cybersecurity • Log Analysis • Intrusion Detection • Python
