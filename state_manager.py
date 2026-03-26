from dataclasses import dataclass
from collections import defaultdict

@dataclass
class ShareEvent:
    event_id:    str
    info_id:     str
    sender_id:   str
    receiver_id: str
    timestamp:   float
    user_type:   str
    step:        int = 0


class PropagationState:
    """
    Stores the full propagation history for all info_ids.
    Think of this as the database for the simulation.
    """

    def __init__(self):
        # All raw events grouped by info_id
        self.events: dict[str, list[ShareEvent]] = defaultdict(list)

        # Tree: info_id -> sender -> [receivers]
        self.tree: dict[str, dict[str, list[str]]] = \
            defaultdict(lambda: defaultdict(list))

        # All users who received or sent a given info_id
        self.reached: dict[str, set[str]] = defaultdict(set)

        # Depth of each user from origin
        self.depth_map: dict[str, dict[str, int]] = defaultdict(dict)

    def record(self, event: ShareEvent):
        """Add one share event to the state."""
        self.events[event.info_id].append(event)
        self.tree[event.info_id][event.sender_id].append(event.receiver_id)
        self.reached[event.info_id].add(event.sender_id)
        self.reached[event.info_id].add(event.receiver_id)

        # Update depth
        if event.sender_id not in self.depth_map[event.info_id]:
            self.depth_map[event.info_id][event.sender_id] = 0

        sender_depth = self.depth_map[event.info_id].get(event.sender_id, 0)
        prev = self.depth_map[event.info_id].get(event.receiver_id, 999)
        self.depth_map[event.info_id][event.receiver_id] = min(prev, sender_depth + 1)

    def reset(self):
        self.__init__()