# Port Status Checker

A Python network utility developed for the **VirtualWorks Cyber Security Internship** (`task2`). It checks whether a specific port on a given system is open or closed.

## Features
- Accepts custom IP addresses or hostnames (defaults to `127.0.0.1` localhost)
- Validates port ranges (`1` to `65535`)
- Uses Python's built-in `socket` module with timeout handling

## How to Run
1. Run the script in your terminal:
   ```bash
   python port_checker.py
