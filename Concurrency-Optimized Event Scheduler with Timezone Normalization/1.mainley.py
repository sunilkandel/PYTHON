import threading
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from bisect import insort
from typing import List, Optional, Dict

# ------------------------------
# Custom Exception
# ------------------------------
class OverlapError(Exception):
    pass

# ------------------------------
# Event Class
# ------------------------------
class Event:
    def __init__(self, user: str, start: datetime, end: datetime, recurrence: Optional[str] = None):
        self.user = user
        self.start = start.astimezone(ZoneInfo("UTC"))
        self.end = end.astimezone(ZoneInfo("UTC"))
        self.recurrence = recurrence

        if self.start >= self.end:
            raise ValueError("Start time must be before end time")

    def __repr__(self):
        return f"<Event {self.user}: {self.start} to {self.end} ({self.recurrence})>"

    def generate_occurrences(self, until: datetime) -> List['Event']:
        events = []
        current_start = self.start
        current_end = self.end

        while current_start <= until:
            events.append(Event(self.user, current_start, current_end))
            if self.recurrence == "daily":
                delta = timedelta(days=1)
            elif self.recurrence == "weekly":
                delta = timedelta(weeks=1)
            elif self.recurrence == "monthly":
                delta = timedelta(days=30)  # Simplified
            else:
                break
            current_start += delta
            current_end += delta
        return events

# ------------------------------
# Scheduler Class
# ------------------------------
class Scheduler:
    def __init__(self):
        self.events: Dict[str, List[Event]] = {}
        self.lock = threading.Lock()

    def _convert_to_utc(self, dt_str: str, tz: str) -> datetime:
        return datetime.fromisoformat(dt_str).replace(tzinfo=ZoneInfo(tz)).astimezone(ZoneInfo("UTC"))

    def _has_overlap(self, user_events: List[Event], new_event: Event) -> bool:
        for event in user_events:
            if event.start < new_event.end and new_event.start < event.end:
                return True
        return False

    def add_event(self, user: str, start: str, end: str, tz: str = "UTC", recurrence: Optional[str] = None):
        start_utc = self._convert_to_utc(start, tz)
        end_utc = self._convert_to_utc(end, tz)
        new_event = Event(user, start_utc, end_utc, recurrence)

        with self.lock:
            if user not in self.events:
                self.events[user] = []

            if self._has_overlap(self.events[user], new_event):
                raise OverlapError(f"Event for {user} overlaps with existing events.")

            insort(self.events[user], new_event, key=lambda e: e.start)

    def query_events(self, user: str, start: str, end: str) -> List[Event]:
        start_dt = datetime.fromisoformat(start.replace("Z", "+00:00"))
        end_dt = datetime.fromisoformat(end.replace("Z", "+00:00"))
        result = []

        with self.lock:
            for event in self.events.get(user, []):
                if event.recurrence:
                    instances = event.generate_occurrences(end_dt)
                    for inst in instances:
                        if inst.end > start_dt and inst.start < end_dt:
                            result.append(inst)
                else:
                    if event.end > start_dt and event.start < end_dt:
                        result.append(event)

        return sorted(result, key=lambda e: e.start)

# ------------------------------
# Example Usage (Put at bottom)
# ------------------------------
if __name__ == "__main__":
    scheduler = Scheduler()

    # Add single event
    scheduler.add_event("user1", "2025-05-14T09:00:00", "2025-05-14T10:00:00", tz="Asia/Kathmandu")

    # Overlapping event (should raise)
    try:
        scheduler.add_event("user1", "2025-05-14T09:30:00", "2025-05-14T10:30:00", tz="Asia/Kathmandu")
    except OverlapError as e:
        print("Caught expected overlap:", e)

    # Add recurring event
    scheduler.add_event("user2", "2025-05-14T09:00:00", "2025-05-14T10:00:00", tz="UTC", recurrence="daily")

    # Query events
    results = scheduler.query_events("user2", "2025-05-14T00:00:00Z", "2025-05-17T00:00:00Z")
    for event in results:
        print(event)
