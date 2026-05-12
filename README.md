# Web Vulnerability Scanner (OWASP-Based)

A lightweight Python tool to identify common web vulnerabilities such as SQL Injection and Cross-Site Scripting (XSS).

## Features
- Detects basic SQL Injection patterns
- Detects reflected XSS payloads
- Simple command-line interface

## Tech Stack
- Python
- Requests

## How It Works
The tool injects common attack payloads into URL parameters and analyzes server responses to identify potential vulnerabilities.

## Usage
```bash
python scanner.py
