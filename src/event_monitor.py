"""
Generic Event Monitoring & Notification Template

This script monitors new events from a data source,
applies business rules, and triggers notifications.

Designed for scheduled execution.
"""

import json
import logging
import ssl
import smtplib
from email.mime.text import MIMEText
from typing import Dict, List

# ================= PATHS =================

CONFIG_FILE = "config/config.json"
RECIPIENTS_FILE = "config/recipients.json"
STATE_FILE = "state/state.json"
NOTIFIED_FILE = "state/notified.json"
LOG_FILE = "logs/events.log"

# ================= LOGGING =================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# ================= UTILITIES =================

def load_json(path: str, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save_json(path: str, data) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


# ================= STATE =================

def load_state() -> int:
    return int(load_json(STATE_FILE, 0))


def save_state(value: int) -> None:
    save_json(STATE_FILE, value)


# ================= NOTIFICATION TRACKING =================

def was_notified(entity_id: str, date_key: str, notified: Dict) -> bool:
    return date_key in notified and entity_id in notified[date_key]


def mark_notified(entity_id: str, date_key: str, notified: Dict) -> None:
    notified.setdefault(date_key, {})[entity_id] = True


# ================= EMAIL =================

def send_email(config: Dict, recipients: List[str], subject: str, body: str) -> None:
    msg = MIMEText(body, "plain", "utf-8")
    msg["From"] = config["email_sender"]
    msg["To"] = ", ".join(recipients)
    msg["Subject"] = subject

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(
        config["smtp_server"],
        config["smtp_port"],
        context=context,
        timeout=30
    ) as server:
        server.login(
            config["smtp_user"],
            config["smtp_password"]
        )
        server.send_message(msg)


# ================= BUSINESS RULE =================

def should_notify(event: Dict) -> bool:
    """
    Define your business rule here.
    """
    return event.get("severity", 0) >= 5


# ================= MAIN =================

def main() -> None:
    config = load_json(CONFIG_FILE, {})
    recipients_map = load_json(RECIPIENTS_FILE, {})
    notified = load_json(NOTIFIED_FILE, {})
    last_id = load_state()

    # Placeholder: replace with real data source
    events = fetch_events_since(last_id)

    if not events:
        logging.info("No new events.")
        return

    max_id = last_id

    for event in events:
        max_id = event["id"]

        if not should_notify(event):
            continue

        date_key = event["date"]
        entity_id = str(event["entity_id"])

        if was_notified(entity_id, date_key, notified):
            continue

        recipients = recipients_map.get(event["category"])
        if not recipients:
            logging.warning(f"No recipients for category {event['category']}")
            continue

        send_email(
            config,
            recipients,
            "Automated Event Notification",
            event["message"]
        )

        mark_notified(entity_id, date_key, notified)
        logging.info(f"Notification sent | Event {event['id']}")

    save_state(max_id)
    save_json(NOTIFIED_FILE, notified)


# ================= DATA SOURCE PLACEHOLDER =================

def fetch_events_since(last_id: int) -> List[Dict]:
    """
    Replace this function with:
    - Database query
    - API call
    - File scan
    """
    return []


if __name__ == "__main__":
    main()
