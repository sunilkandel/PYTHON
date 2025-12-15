if __name__ == "__main__":
    scheduler = Scheduler()

    # Add single event
    scheduler.add_event("user1", "2025-05-14T09:00:00", "2025-05-14T10:00:00", tz="Asia/Kathmandu")

    # Overlapping event (should raise)
    try:
        scheduler.add_event("user1", "2025-05-14T09:30:00", "2025-05-14T10:30:00", tz="Asia/Kathmandu")
    except OverlapError as e:
        print("Caught expected overlap:", e)

    # Add recurring daily event
    scheduler.add_event("user2", "2025-05-14T09:00:00", "2025-05-14T10:00:00", tz="UTC", recurrence="daily")

    # Query events
    results = scheduler.query_events("user2", "2025-05-14T00:00:00Z", "2025-05-17T00:00:00Z")
    for event in results:
        print(event)
