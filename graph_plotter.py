import matplotlib
matplotlib.use("Agg")  # non-interactive backend for saving to file
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx


NODE_COLORS = {
    "normal": "#4A90D9",
    "active": "#F5A623",
    "bot":    "#D0021B",
}


def plot_network(G, reached_users: set, title: str = "Propagation Network",
                 save_path: str = "storage/network_plot.png"):
    """
    Draws the full network graph.
    - Blue  = normal users
    - Orange= active users
    - Red   = bot users
    - Large nodes = users who received the information
    """
    fig, ax = plt.subplots(figsize=(14, 10))
    fig.patch.set_facecolor("#0D1117")
    ax.set_facecolor("#0D1117")

    pos = nx.spring_layout(G, seed=42, k=0.8)

    # Node colors and sizes
    colors = []
    sizes  = []
    for node in G.nodes():
        uid  = G.nodes[node]["user_id"]
        utype= G.nodes[node]["user_type"]
        colors.append(NODE_COLORS[utype])
        sizes.append(400 if uid in reached_users else 120)

    # Draw edges
    nx.draw_networkx_edges(G, pos, ax=ax, alpha=0.15, edge_color="#FFFFFF", width=0.5)

    # Draw nodes
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=colors,
                           node_size=sizes, alpha=0.9)

    # Labels only for reached users
    labels = {n: G.nodes[n]["user_id"].replace("user_", "U")
              for n in G.nodes() if G.nodes[n]["user_id"] in reached_users}
    nx.draw_networkx_labels(G, pos, labels=labels, ax=ax,
                            font_size=6, font_color="white")

    # Legend
    patches = [mpatches.Patch(color=c, label=t.capitalize())
               for t, c in NODE_COLORS.items()]
    patches.append(mpatches.Patch(color="white", label="Large = Infected"))
    ax.legend(handles=patches, loc="upper left",
              facecolor="#161B22", labelcolor="white", fontsize=9)

    ax.set_title(title, color="white", fontsize=14, pad=15)
    ax.axis("off")
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close()
    print(f"Network plot saved to: {save_path}")