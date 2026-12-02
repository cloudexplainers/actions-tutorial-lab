"""A small to-do list: add tasks, and find the ones that are overdue."""
from datetime import datetime, timedelta, timezone

UTC = timezone.utc  # datetime.UTC is new in Python 3.11


def add(tasks, title, due=None):
    """Add a task. `due` is a time with a time zone, or None."""
    if not title.strip():
        raise ValueError("a task needs a title")
    tasks.append({"title": title.strip(), "due": due, "done": False})
    return tasks[-1]


def overdue(tasks, now=None):
    """Tasks not done whose due time has passed."""
    now = now or datetime.now(UTC)
    return [t for t in tasks if not t["done"] and t["due"] is not None and t["due"] < now]


def due_soon(tasks, now=None, hours=24):
    """Tasks not done that are due within the next `hours` hours."""
    now = now or datetime.now(UTC)
    soon = now + timedelta(hours=hours)
    return [t for t in tasks if not t["done"] and t["due"] is not None and now <= t["due"] <= soon]
