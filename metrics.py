import time
from propagation.state_manager import PropagationState, ShareEvent


class MetricsEngine:
    """
    Computes all behavioural metrics for a given info_id.
    These metrics feed into Person C's analysis module.
    """

    def __init__(self, state: PropagationState):
        self.state = state

    def spread_speed(self, info_id: str) -> float:
        """
        Average shares per step.
        Higher = faster spread = riskier.
        """
        events = self.state.events[info_id]
        if not events:
            return 0.0
        max_step = max(e.step for e in events)
        if max_step == 0:
            return float(len(events))
        return len(events) / max_step

    def reach(self, info_id: str) -> int:
        """Total unique users who touched this info."""
        return len(self.state.reached[info_id])

    def depth(self, info_id: str) -> int:
        """Longest propagation chain from origin."""
        depths = self.state.depth_map[info_id]
        return max(depths.values()) if depths else 0

    def clustering(self, info_id: str, adjacency: dict) -> float:
        """
        What fraction of involved users are connected to each other?
        High clustering = echo chamber pattern.
        """
        users = list(self.state.reached[info_id])
        if len(users) < 2:
            return 0.0
        user_set = set(users)
        links = 0
        possible = 0
        for u in users:
            neighbors_in_spread = [n for n in adjacency.get(u, []) if n in user_set]
            k = len(neighbors_in_spread)
            possible += k
            links += k
        if possible == 0:
            return 0.0
        return round(links / (len(users) * (len(users) - 1)), 4)

    def bot_ratio(self, info_id: str) -> float:
        """Fraction of sharers who are bots."""
        events = self.state.events[info_id]
        if not events:
            return 0.0
        bots = sum(1 for e in events if e.user_type == "bot")
        return round(bots / len(events), 4)

    def per_step_counts(self, info_id: str) -> dict[int, int]:
        """Returns {step: share_count} — useful for timeline charts."""
        counts: dict[int, int] = {}
        for e in self.state.events[info_id]:
            counts[e.step] = counts.get(e.step, 0) + 1
        return dict(sorted(counts.items()))

    def compute_all(self, info_id: str, adjacency: dict) -> dict:
        """Returns all metrics as one dict. Main method called by other modules."""
        return {
            "info_id":      info_id,
            "spread_speed": self.spread_speed(info_id),
            "reach":        self.reach(info_id),
            "depth":        self.depth(info_id),
            "clustering":   self.clustering(info_id, adjacency),
            "bot_ratio":    self.bot_ratio(info_id),
            "total_events": len(self.state.events[info_id]),
            "per_step":     self.per_step_counts(info_id),
        }