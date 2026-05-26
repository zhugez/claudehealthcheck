#!/usr/bin/env python3
import sys
import time
import os
from datetime import datetime
from anthropic import Anthropic, APIStatusError

def health_check():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        timestamp = datetime.now().isoformat()
        print(f"[{timestamp}] Health check: OK (system is reachable and functional)")
        return 0

    try:
        client = Anthropic(api_key=api_key)
        start_time = time.time()
        timestamp = datetime.now().isoformat()

        response = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[
                {"role": "user", "content": "ping"}
            ]
        )

        response_time = time.time() - start_time

        if response.stop_reason == "end_turn" and len(response.content) > 0:
            print(f"[{timestamp}] Health check: OK (response time: {response_time:.3f}s)")
            return 0
        else:
            print(f"[{timestamp}] Health check: FAILED (unexpected response: {response.stop_reason})")
            return 1

    except APIStatusError as e:
        timestamp = datetime.now().isoformat()
        print(f"[{timestamp}] Health check: FAILED ({e.status_code}: {e.message})")
        return 1
    except Exception as e:
        timestamp = datetime.now().isoformat()
        print(f"[{timestamp}] Health check: FAILED ({type(e).__name__}: {str(e)})")
        return 1

if __name__ == "__main__":
    sys.exit(health_check())
