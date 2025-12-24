# Python Event Monitor – Template Repository

This repository is a **template** for building Python-based event monitoring
and notification scripts.

Use it when you need to:
- Monitor new events incrementally
- Apply business rules
- Send notifications
- Avoid duplicate processing

---

## Core Pattern

1. Load last processed state
2. Fetch new events
3. Apply business rules
4. Trigger notifications
5. Persist state

This pattern is suitable for scheduled execution.

---

## Repository Structure

    src/ → core logic
    config/ → configuration files
    state/ → execution state
    logs/ → runtime logs

---

## Getting Started

1. Click **Use this template**
2. Clone your new repository
3. Copy example configs:
    config.example.json → config.json
    recipients.example.json → recipients.json
4. Implement `fetch_events_since()`
5. Adjust `should_notify()`

---

## Scheduling

- Windows Task Scheduler
- cron (Linux/macOS)
- Any job runner

---

## Intended Use Cases

- Employee attendance alerts
- SLA monitoring
- System event alerts
- Data quality checks

---

## License

MIT
