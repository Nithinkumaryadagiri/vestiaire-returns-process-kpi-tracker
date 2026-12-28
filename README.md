# Returns Process KPI Tracker

Synthetic learning project built to practise Vestiaire Collective process and tools engineering work. All data is synthetic, no employer data is used and nothing here is production software.

## Purpose

Tracks return cases across six hubs, measures cycle time by stage, flags SLA breaches and ranks process bottlenecks for weekly operations reviews.

## Stack

Python, Jira, Confluence, Excel, KPI Design

## Run

```bash
python3 main.py
python3 -m pytest -q
```

## Design notes

- Small pure Python modules with dataclasses, so logic is testable without external services.
- Configuration lives in config.json and mirrors the thresholds used in the sample run.
- Outputs are plain text summaries designed to map to Jira tickets, Confluence pages, Sheets tables and Slack updates.
- Process documentation, acceptance criteria and KPI definitions are described in ARCHITECTURE.md.
