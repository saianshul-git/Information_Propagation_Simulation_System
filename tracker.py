from propagation.state_manager import PropagationState, ShareEvent


class PropagationTracker:
    """
    Acts as the bridge between Person A's event generator
    and the PropagationState store.
    """

    def __init__(self, state: PropagationState):
        self.state = state

    def ingest(self, raw_event: dict):
        """
        Accepts a raw dict event from event_generator.py
        and converts it into a ShareEvent before storing.
        """
        event = ShareEvent(
            event_id=    raw_event["event_id"],
            info_id=     raw_event["info_id"],
            sender_id=   raw_event["sender_id"],
            receiver_id= raw_event["receiver_id"],
            timestamp=   raw_event["timestamp"],
            user_type=   raw_event["user_type"],
            step=        raw_event.get("step", 0),
        )
        self.state.record(event)

    def ingest_all(self, raw_events: list[dict]):
        """Ingest a full list of events at once."""
        for e in raw_events:
            self.ingest(e)