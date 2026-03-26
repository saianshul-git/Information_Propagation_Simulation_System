import networkx as nx
import random

def create_network(num_users=50, seed=42):
    """
    Creates a simulated social network using a scale-free graph model.
    Scale-free means a few users have many connections (like real social media).
    Returns a NetworkX graph with user attributes.
    """
    random.seed(seed)

    # Barabasi-Albert model: realistic social network topology
    G = nx.barabasi_albert_graph(n=num_users, m=2, seed=seed)

    # Assign user types to each node
    user_types = ["normal", "active", "bot"]
    weights = [0.7, 0.2, 0.1]  # 70% normal, 20% active, 10% bot

    for node in G.nodes():
        G.nodes[node]["user_type"] = random.choices(user_types, weights=weights)[0]
        G.nodes[node]["user_id"] = f"user_{node}"

    return G


def get_adjacency(G):
    """
    Returns adjacency list as a plain dict.
    Example: {"user_0": ["user_1", "user_3"], ...}
    """
    adj = {}
    for node in G.nodes():
        uid = G.nodes[node]["user_id"]
        neighbors = [G.nodes[n]["user_id"] for n in G.neighbors(node)]
        adj[uid] = neighbors
    return adj


def get_user_types(G):
    """
    Returns dict of user_id -> user_type.
    Example: {"user_0": "normal", "user_1": "bot", ...}
    """
    return {G.nodes[n]["user_id"]: G.nodes[n]["user_type"] for n in G.nodes()}


if __name__ == "__main__":
    G = create_network(50)
    print(f"Nodes: {G.number_of_nodes()}, Edges: {G.number_of_edges()}")
    adj = get_adjacency(G)
    print("Sample adjacency (user_0):", adj.get("user_0"))
    types = get_user_types(G)
    print("Sample user types:", dict(list(types.items())[:5]))