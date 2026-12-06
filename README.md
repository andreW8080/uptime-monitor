# Uptime Monitor

A Python tool that checks whether websites are up, measures how fast they respond, and repeats the checks on a schedule.

This is the first stage of a larger project. The goal is a full monitoring service with a database, alerts, a public status page and deployment on AWS. See the [roadmap](#roadmap) below.

## Features

- Checks a list of websites and marks each one **UP**, **SLOW** or **DOWN**
- Measures response time in milliseconds
- Treats HTTP error codes (4xx and 5xx) as DOWN
- Handles timeouts and connection errors, so one failing site doesn't stop the others being checked
- Repeats checks automatically every 60 seconds, with a timestamp on each round
- Prints a summary after each round (how many sites are up, slow and down)
- Settings such as the timeout and the slow threshold are kept in one place, at the top of the file

## Example output

```
Uptime monitor started. Press Ctrl+C to stop.

Check at 2026-12-06 21:15:02
------------------------------------------------------------
https://www.reddit.com/             UP    200    143 ms
https://www.github.com              UP    200    201 ms
https://www.jagex.com/              UP    200     88 ms
https://no-such-site-12345.com      DOWN  (could not connect)
------------------------------------------------------------
3 UP, 0 SLOW, 1 DOWN
Next check in 60 seconds...
```

## How it works

```mermaid
flowchart TD
    A[Start] --> B[Record timestamp for this round]
    B --> C[Take next website from the list]
    C --> D[Send HTTP GET request with a timeout]
    D -->|No response| E[Mark DOWN]
    D -->|Response received| F{Status code 400 or above?}
    F -->|Yes| E
    F -->|No| G{Slower than threshold?}
    G -->|Yes| H[Mark SLOW]
    G -->|No| I[Mark UP]
    E --> J{More websites?}
    H --> J
    I --> J
    J -->|Yes| C
    J -->|No| K[Print summary]
    K --> L[Wait 60 seconds]
    L --> B
```

## Getting started

### Requirements

- Python 3.9 or newer
- [requests](https://pypi.org/project/requests/)

### Install and run

```bash
git clone https://github.com/YOUR-USERNAME/uptime-monitor.git
cd uptime-monitor
pip install -r requirements.txt
python monitor.py
```

Press **Ctrl+C** to stop the monitor.

### Configuration

Edit the settings at the top of `monitor.py`:

| Setting | Default | What it does |
|---|---|---|
| `TIMEOUT_SECONDS` | `5` | How long to wait for a site before marking it DOWN |
| `SLOW_THRESHOLD_MS` | `1000` | Response time (ms) above which a site is marked SLOW |
| `CHECK_INTERVAL_SECONDS` | `60` | Time between rounds of checks |
| `WEBSITES` | 4 example sites | The list of URLs to monitor |

## Design decisions

- **Settings as named constants.** Values like the timeout and the slow threshold have names instead of numbers buried in the code, so they're easy to find and change.
- **Data kept separate from logic.** Adding a site means adding one line to `WEBSITES`; the checking code doesn't change.
- **Fault isolation.** Each check is wrapped in its own `try`/`except`, so a timeout or DNS failure on one site is recorded as DOWN and the rest of the list is still checked.
- **Specific errors before general ones.** Timeouts are caught separately from other connection errors so the output says *why* a site is down.
- **Every request has a timeout.** Without one, a site that never responds could hang the monitor forever.
- **Sortable timestamps.** Times use year-month-day order (`2026-12-06 21:15:02`), so they sort correctly as text, ready for storing in a database later.

## Roadmap

- [x] Check one website: status code, response time, UP/SLOW/DOWN
- [x] Check a list of websites with a summary
- [x] Handle timeouts and connection errors
- [x] Repeat checks on a schedule
- [ ] Move the checking logic into a reusable `check_site()` function
- [ ] Store every check in a SQLite database
- [ ] Automated tests with pytest
- [ ] REST API with FastAPI to add and remove monitored sites
- [ ] Status page with uptime %, average and p95 response times, and outage history
- [ ] Docker container and GitHub Actions CI
- [ ] Deploy to AWS (Lambda + EventBridge for scheduled checks, SNS email alerts), managed with Terraform

## Built with

- Python
- [requests](https://requests.readthedocs.io/) for HTTP requests
