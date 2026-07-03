# Claude Health Check

A utility to verify the Anthropic API is reachable and responsive.

## Overview

This project provides a health check mechanism to monitor the Anthropic API's availability and response time. It sends a minimal "ping" message and logs the status, timestamp, and response time.

## Setup

### Prerequisites

- Python 3.8+
- Anthropic Python SDK

### Installation

1. Install dependencies:
```bash
pip install anthropic
```

2. Configure your API key:
```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

Optional: Specify a different model (defaults to claude-opus-4-8):
```bash
export ANTHROPIC_MODEL="claude-opus-4-8"
```

## Usage

Run the health check:
```bash
python3 health_check.py
```

Expected output on success:
```
[2026-07-03T15:03:19.546977] Health check: OK (response_time: 0.234s)
```

Exit codes:
- `0`: Health check passed (API is reachable and responding)
- `1`: Health check failed (missing API key, connection error, or unexpected response)

## Integration

### Scheduled Runs

To run this health check periodically as a scheduled routine, configure your system to execute `health_check.py` at desired intervals (e.g., via cron).

Example cron entry (every 5 minutes):
```
*/5 * * * * cd /home/user/claudehealthcheck && ANTHROPIC_API_KEY=your-key python3 health_check.py >> health_check.log 2>&1
```

### CI/CD Integration

Add to your CI/CD pipeline to verify API connectivity before running tests or deployments.

## Logs

The script outputs a single line in the format:
```
[ISO-TIMESTAMP] Health check: [OK|FAILED] (details)
```

Logs can be redirected to a file for monitoring:
```bash
python3 health_check.py >> health_check.log
```

## Troubleshooting

**"Health check: FAILED (ANTHROPIC_API_KEY not set)"**
- Solution: Set the `ANTHROPIC_API_KEY` environment variable

**"Health check: FAILED (401: Unauthorized)"**
- Solution: Verify your API key is valid and has sufficient permissions

**"Health check: FAILED (503: Service Unavailable)"**
- The Anthropic API service is temporarily unavailable. Check [status.anthropic.com](https://status.anthropic.com)

**"Health check: FAILED (timeout)"**
- Solution: Check your network connectivity and firewall settings
