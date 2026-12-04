# src/preprocessing/pam_log_parser.py

import re
from datetime import datetime

SUDO_PATTERN = re.compile(
    r'(?P<timestamp>\w+\s+\d+\s+\d+:\d+:\d+)\s+'
    r'(?P<host>\S+)\s+sudo:\s+'
    r'(?P<user>\S+)\s*:\s+'
    r'TTY=(?P<tty>[^;]+)\s*;\s*'
    r'PWD=(?P<pwd>[^;]+)\s*;\s*'
    r'USER=(?P<target_user>[^;]+)\s*;\s*'
    r'COMMAND=(?P<command>.+)'
)

def parse_sudo_log_line(line: str):
    """
    Parse a single sudo log entry.
    Returns structured dict or None if not sudo.
    """
    match = SUDO_PATTERN.search(line)
    if not match:
        return None

    data = match.groupdict()

    try:
        data["timestamp"] = datetime.strptime(
            data["timestamp"], "%b %d %H:%M:%S"
        ).isoformat()
    except Exception:
        data["timestamp"] = None

    return {
        "event_type": "SUDO_COMMAND",
        "timestamp": data["timestamp"],
        "host": data["host"],
        "user": data["user"],
        "target_user": data["target_user"],
        "command": data["command"].strip(),
        "pwd": data["pwd"],
        "tty": data["tty"],
        "raw_line": line.strip()
    }


def parse_pam_log_file(log_path):
    """
    Parse entire auth.log / secure file.
    """
    events = []

    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            event = parse_sudo_log_line(line)
            if event:
                events.append(event)

    return events


if __name__ == "__main__":
    logs = parse_pam_log_file("/var/log/auth.log")
    print(f"Parsed {len(logs)} sudo events")
    print(logs[:2])
