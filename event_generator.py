import random
import time
from simulation.network import create_network, get_adjacency, get_user_types

# Sharing probability per user type
SHARE_PROBABILITY = {
    "normal": 0.3,
    "active": 0.6,
    "bot":    0.9,
}

def generate_events(G, info_id="info_001", origin_node=0, steps=10, seed=42):
    """
    Simulates information spreading from an origin user through the network.

    Parameters:
        G          : NetworkX graph from network.py
        info_id    : identifier for this piece of information
        origin_node: which node starts the spread
        steps      : how many simulation steps to run
        seed       : for reproducibility

    Returns:
        List of event dicts, each representing one share action.
    """
    random.seed(seed)
    adjacency = get_adjacency(G)
    user_types = get_user_types(G)

    origin_uid = f"user_{origin_node}"
    events = []
    current_time = time.time()

    # Set of users who currently have the information
    infected = {origin_uid}
    # Set of users who have already shared (don't share twice)
    shared = set()

    for step in range(steps):
        new_infected = set()
        step_time = current_time + step * 2  # each step = 2 seconds apart

        for uid in list(infected):
            if uid in shared:
                continue

            user_type = user_types.get(uid, "normal")
            prob = SHARE_PROBABILITY[user_type]

            for neighbor in adjacency.get(uid, []):
                if neighbor not in infected:
                    if random.random() < prob:
                        # This user shares to this neighbor
                        event = {
                            "event_id":  f"evt_{len(events)}",
                            "info_id":   info_id,
                            "sender_id": uid,
                            "receiver_id": neighbor,
                            "timestamp": step_time + random.uniform(0, 1),
                            "user_type": user_type,
                            "step":      step,
                        }
                        events.append(event)
                        new_infected.add(neighbor)

            shared.add(uid)

        infected.update(new_infected)

        if not new_infected:
            print(f"  Spread stopped naturally at step {step}")
            break

    return events


if __name__ == "__main__":
    from simulation.network import create_network
    G = create_network(50)
    events = generate_events(G, info_id="info_001", origin_node=0, steps=10)
    print(f"Total events generated: {len(events)}")
    print("First event:", events[0] if events else "none")
    print("Last event: ", events[-1] if events else "none")