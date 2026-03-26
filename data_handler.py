import json
import os
from datetime import datetime


EVENTS_PATH = "storage/event_log.json"
RESULTS_PATH = "storage/analysis_results.json"


def save_events(events: list[dict], path: str = EVENTS_PATH):
    """Save raw simulation events to JSON."""
    os.makedirs("storage", exist_ok=True)
    with open(path, "w") as f:
        json.dump(events, f, indent=2)
    print(f"Saved {len(events)} events to {path}")


def load_events(path: str = EVENTS_PATH) -> list[dict]:
    """Load events from JSON file."""
    if not os.path.exists(path):
        print(f"No event log found at {path}")
        return []
    with open(path) as f:
        return json.load(f)


def save_results(summary: dict, path: str = RESULTS_PATH):
    """Save analysis results to JSON."""
    os.makedirs("storage", exist_ok=True)
    summary_serializable = _make_serializable(summary)
    with open(path, "w") as f:
        json.dump(summary_serializable, f, indent=2)
    print(f"Saved analysis results to {path}")


def load_results(path: str = RESULTS_PATH) -> dict:
    """Load analysis results from JSON."""
    if not os.path.exists(path):
        print(f"No results found at {path}")
        return {}
    with open(path) as f:
        return json.load(f)


def _make_serializable(obj):
    """Recursively convert non-serializable types (sets, etc.) to lists."""
    if isinstance(obj, dict):
        return {k: _make_serializable(v) for k, v in obj.items()}
    elif isinstance(obj, (set, tuple)):
        return list(obj)
    elif isinstance(obj, list):
        return [_make_serializable(i) for i in obj]
    else:
        return obj