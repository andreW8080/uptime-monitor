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


def check_site(url):
    """Check one website and return the result as a dictionary."""
    # Send the request; if the site doesn't respond, return a DOWN result
    try:
        response = requests.get(url, timeout=TIMEOUT_SECONDS)
    except requests.exceptions.Timeout:
        return {
            "url": url,
            "status": "DOWN",
            "status_code": None,
            "response_time_ms": None,
            "error": f"timed out after {TIMEOUT_SECONDS}s",
        }
    except requests.exceptions.RequestException:
        return {
            "url": url,
            "status": "DOWN",
            "status_code": None,
            "response_time_ms": None,
            "error": "could not connect",
        }

    response_time_ms = round(response.elapsed.total_seconds() * 1000)

    # Decide UP, SLOW or DOWN from the status code and response time
    if response.status_code >= 400:
        status = "DOWN"
    elif response_time_ms > SLOW_THRESHOLD_MS:
        status = "SLOW"
    else:
        status = "UP"

    return {
        "url": url,
        "status": status,
        "status_code": response.status_code,
        "response_time_ms": response_time_ms,
        "error": None,
    }


def print_result(result):
    """Print one check result as a single aligned line."""
    if result["error"]:
        print(f"{result['url']:<35} {result['status']:<5} ({result['error']})")
    else:
        print(
            f"{result['url']:<35} {result['status']:<5} "
            f"{result['status_code']}  {result['response_time_ms']:>5} ms"
        )


def run_checks(websites):
    """Check every website once, print each result and a summary."""
    counts = {"UP": 0, "SLOW": 0, "DOWN": 0}

    checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print()
    print(f"Check at {checked_at}")
    print("-" * 60)

    # Check each site, show the result and add it to the counts
    for url in websites:
        result = check_site(url)
        print_result(result)
        counts[result["status"]] += 1

    print("-" * 60)
    print(f"{counts['UP']} UP, {counts['SLOW']} SLOW, {counts['DOWN']} DOWN")


def main():
    """Run checks forever, pausing between rounds, until Ctrl+C."""
    print("Uptime monitor started. Press Ctrl+C to stop.")
    try:
        # Repeat every CHECK_INTERVAL_SECONDS until the user presses Ctrl+C
        while True:
            run_checks(WEBSITES)
            print(f"Next check in {CHECK_INTERVAL_SECONDS} seconds...")
            time.sleep(CHECK_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        print()
        print("Monitor stopped.")


# Only start the monitor when this file is run directly (not when imported)
if __name__ == "__main__":
    main()