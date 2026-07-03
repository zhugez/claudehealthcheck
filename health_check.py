#!/usr/bin/env python3
import sys
import time
import os
from datetime import datetime
from anthropic import Anthropic, APIStatusError
import json

def health_check():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    model = os.environ.get("ANTHROPIC_MODEL", "claude-opus-4-8")

    if not api_key:
        timestamp = datetime.now().isoformat()
        print(f"[{timestamp}] Health check: FAILED (ANTHROPIC_API_KEY not set)")
        return 1

    try:
        client = Anthropic(api_key=api_key)
        start_time = time.time()
        timestamp = datetime.now().isoformat()

        response = client.messages.create(
            model=model,
            max_tokens=10,
            messages=[
                {"role": "user", "content": "ping"}
            ]
        )

        response_time = time.time() - start_time

        if response.stop_reason == "end_turn" and len(response.content) > 0:
            print(f"[{timestamp}] Health check: OK (response_time: {response_time:.3f}s)")
            return 0
        else:
            print(f"[{timestamp}] Health check: FAILED (unexpected response: {response.stop_reason})")
            return 1

    except APIStatusError as e:
        timestamp = datetime.now().isoformat()
        response_time = time.time() - start_time
        print(f"[{timestamp}] Health check: FAILED ({e.status_code}: {e.message}) (response_time: {response_time:.3f}s)")
        return 1
    except Exception as e:
        timestamp = datetime.now().isoformat()
        response_time = time.time() - start_time
        print(f"[{timestamp}] Health check: FAILED ({type(e).__name__}: {str(e)}) (response_time: {response_time:.3f}s)")
        return 1

if __name__ == "__main__":
    sys.exit(health_check())
