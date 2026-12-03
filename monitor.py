# Uptime Monitor - checks whether a website is up and how fast it responds
# Step 1: check a single website

import requests

# Settings (UPPERCASE names mean "this value never changes while the program runs")
TIMEOUT_SECONDS = 5
SLOW_THRESHOLD_MS = 1000

url = "https://www.github.com"

# Visit the website. Give up if it takes longer than TIMEOUT_SECONDS.
response = requests.get(url, timeout=TIMEOUT_SECONDS)

status_code = response.status_code

# elapsed.total_seconds() gives the time in seconds (a float).
# Convert response time from seconds to milliseconds
response_ms = round(response.elapsed.total_seconds() * 1000)

# Determine website status based on status code and response time
if 200 <= status_code < 300 and response_ms < SLOW_THRESHOLD_MS:
    status = "UP"
elif 200 <= status_code < 300:
    status = "SLOW"
else:
    status = "DOWN"

print(f"{url} | {status_code} | {response_ms} ms | {status}")