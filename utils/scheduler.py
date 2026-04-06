import functools
import os
import re
from datetime import datetime, timedelta

import pytz


@functools.lru_cache(maxsize=1)
def get_timezone() -> pytz.BaseTzInfo:
    return pytz.timezone(os.getenv("TIMEZONE", "Asia/Kolkata"))


def _validate_time_str(t: str) -> str:
    if not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", t):
        raise ValueError(f"Invalid time format: {t!r}. Expected HH:MM (24h)")
    return t


def get_post_times() -> list[str]:
    """Read POST_TIME_1/2/3 from env. Returns list of validated HH:MM strings."""
    return [
        _validate_time_str(os.getenv("POST_TIME_1", "08:00")),
        _validate_time_str(os.getenv("POST_TIME_2", "13:00")),
        _validate_time_str(os.getenv("POST_TIME_3", "20:00")),
    ]


def ist_to_utc_hhmm(ist_hhmm: str) -> str:
    """Convert IST HH:MM to UTC HH:MM for the schedule library."""
    tz = get_timezone()
    now = datetime.now(tz)
    h, m = map(int, ist_hhmm.split(":"))
    t = now.replace(hour=h, minute=m, second=0, microsecond=0)
    utc_t = t.astimezone(pytz.utc)
    return utc_t.strftime("%H:%M")


def get_next_schedule_iso(post_time: str) -> str:
    """Convert IST HH:MM to next occurrence as ISO 8601 UTC string."""
    hour, minute = map(int, post_time.split(":"))
    now = datetime.now(_tz)
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)

    if target <= now:
        target += timedelta(days=1)

    utc_time = target.astimezone(pytz.utc)
    return utc_time.strftime("%Y-%m-%dT%H:%M:%SZ")


def should_post_now(post_time: str, window_minutes: int = 5) -> bool:
    """Check if current time is within a posting window."""
    hour, minute = map(int, post_time.split(":"))
    now = datetime.now(_tz)
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    diff = abs((now - target).total_seconds())
    return diff <= window_minutes * 60
