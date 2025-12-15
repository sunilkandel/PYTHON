import json

def export_schedule(self, user: str, file_path: str):
    with self.lock:
        data = [{
            "start": e.start.isoformat(),
            "end": e.end.isoformat(),
            "recurrence": e.recurrence
        } for e in self.events.get(user, [])]

    with open(file_path, 'w') as f:
        json.dump(data, f)

def import_schedule(self, user: str, file_path: str):
    with open(file_path, 'r') as f:
        data = json.load(f)

    for item in data:
        self.add_event(
            user,
            item["start"],
            item["end"],
            tz="UTC",
            recurrence=item.get("recurrence")
        )
