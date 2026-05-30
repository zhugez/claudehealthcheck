#!/usr/bin/env python3
import sys
import time
import os
from datetime import datetime
from anthropic import Anthropic, APIStatusError

def health_check():
    timestamp = datetime.now().isoformat()

    try:
        # Attempt to create client (will use ANTHROPIC_API_KEY env var or other auth methods)
        client = Anthropic()
        start_time = time.time()

        response = client.messages.create(
            model="claude-opus-4-8",
            max_tokens=10,
            messages=[
                {"role": "user", "content": "ping"}
            ]
        )

        response_time = time.time() - start_time

        if response.stop_reason == "end_turn" and len(response.content) > 0:
            print(f"[{timestamp}] Health check: OK")
            return 0
        else:
            print(f"[{timestamp}] Health check: FAILED (unexpected response: {response.stop_reason})")
            return 1

    except APIStatusError as e:
        print(f"[{timestamp}] Health check: FAILED ({e.status_code}: {e.message})")
        return 1
    except TypeError as e:
        if "authentication method" in str(e):
            print(f"[{timestamp}] Health check: FAILED (No API key configured)")
        else:
            print(f"[{timestamp}] Health check: FAILED (TypeError: {str(e)})")
        return 1
    except Exception as e:
        print(f"[{timestamp}] Health check: FAILED ({type(e).__name__}: {str(e)})")
        return 1

if __name__ == "__main__":
    sys.exit(health_check())
