# Claude Health Check

A periodic health check routine that verifies connectivity to the Anthropic Claude API.

## Purpose

This script sends a minimal "ping" message to the Claude API and logs the result with:
- Timestamp of the check
- Status (OK or FAILED)
- Response time (when successful)
- Error details (when failed)

## Usage

```bash
python3 health_check.py
```

Output format:
```
[2026-07-08T15:04:07.158878] Health check: OK
[2026-07-08T15:04:07.158878] Health check: FAILED (reason)
```

## Setup

### Requirements

1. **Python 3.7+**
2. **Anthropic SDK**: Install with `pip install anthropic`
3. **API Key**: Set the `ANTHROPIC_API_KEY` environment variable

### Configuration for Scheduled Routine

To run this as a scheduled routine (e.g., via cron or similar), ensure:

1. **Set the API key** in your environment:
   ```bash
   export ANTHROPIC_API_KEY="your-api-key-here"
   ```

2. **Schedule the script** to run periodically:
   ```bash
   # Example: run every 5 minutes
   */5 * * * * cd /home/user/claudehealthcheck && /usr/bin/python3 health_check.py >> health_check.log 2>&1
   ```

3. **Monitor the output** by checking the log file:
   ```bash
   tail -f health_check.log
   ```

## Exit Codes

- `0`: Health check passed (API is reachable)
- `1`: Health check failed (API unreachable or error occurred)

## Environment Variables

- `ANTHROPIC_API_KEY` (required): Your Anthropic API key for authentication
- `ANTHROPIC_BASE_URL` (optional): API base URL (defaults to `https://api.anthropic.com`)

## Troubleshooting

- **"ANTHROPIC_API_KEY not set"**: Ensure the environment variable is exported before running the script
- **"401"**: Check that your API key is valid and has not expired
- **Network errors**: Verify internet connectivity and that the API endpoint is reachable
