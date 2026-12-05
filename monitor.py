import time
from datetime import datetime

import requests

# Settings
TIMEOUT_SECONDS = 5
SLOW_THRESHOLD_MS = 1000
CHECK_INTERVAL_SECONDS = 60

# Websites to check
WEBSITES = [
    "https://www.google.com",
    "https://www.reddit.com/",
    "https://www.jagex.com/",
]

print("Uptime monitor started. Press Ctrl+C to stop.")

try:
    while True:
        # Reset the counters at the start of every round
        up_count = 0
        slow_count = 0
        down_count = 0

        checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print()
        print(f"Check at {checked_at}")
        print("-" * 60)

        for url in WEBSITES:
            try:
                response = requests.get(url, timeout=TIMEOUT_SECONDS)
            except requests.exceptions.Timeout:
                down_count += 1
                print(f"{url:<35} DOWN  (timed out after {TIMEOUT_SECONDS}s)")
                continue
            except requests.exceptions.RequestException:
                down_count += 1
                print(f"{url:<35} DOWN  (could not connect)")
                continue

            response_time_ms = round(response.elapsed.total_seconds() * 1000)

            if response.status_code >= 400:
                status = "DOWN"
                down_count += 1
            elif response_time_ms > SLOW_THRESHOLD_MS:
                status = "SLOW"
                slow_count += 1
            else:
                status = "UP"
                up_count += 1

            print(f"{url:<35} {status:<5} {response.status_code}  {response_time_ms:>5} ms")

        print("-" * 60)
        print(f"{up_count} UP, {slow_count} SLOW, {down_count} DOWN")
        print(f"Next check in {CHECK_INTERVAL_SECONDS} seconds...")

        time.sleep(CHECK_INTERVAL_SECONDS)

except KeyboardInterrupt:
    print()
    print("Monitor stopped.")