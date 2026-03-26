import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot_spread_timeline(per_step: dict, info_id: str,
                         save_path: str = "storage/timeline_plot.png"):
    """
    Line chart: shares per simulation step (spread timeline).
    """
    steps  = list(per_step.keys())
    counts = list(per_step.values())

    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor("#0D1117")
    ax.set_facecolor("#161B22")

    ax.plot(steps, counts, color="#00D4FF", linewidth=2.5,
            marker="o", markersize=6, markerfacecolor="#FF6B6B")
    ax.fill_between(steps, counts, alpha=0.15, color="#00D4FF")

    ax.set_title(f"Spread Timeline — {info_id}", color="white", fontsize=13)
    ax.set_xlabel("Simulation Step", color="#AAAAAA")
    ax.set_ylabel("Share Events", color="#AAAAAA")
    ax.tick_params(colors="#AAAAAA")
    for spine in ax.spines.values():
        spine.set_edgecolor("#333333")
    ax.grid(alpha=0.2, color="#555555")

    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close()
    print(f"Timeline plot saved to: {save_path}")


def plot_metrics_bar(metrics: dict, save_path: str = "storage/metrics_bar.png"):
    """
    Bar chart comparing the key metric values.
    """
    labels = ["Speed", "Reach", "Depth", "Clustering", "Bot Ratio"]
    values = [
        metrics["spread_speed"],
        metrics["reach"],
        metrics["depth"],
        metrics["clustering"] * 10,   # scaled for visibility
        metrics["bot_ratio"] * 10,    # scaled for visibility
    ]
    colors = ["#00D4FF", "#4CAF50", "#FF9800", "#E91E63", "#F44336"]

    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor("#0D1117")
    ax.set_facecolor("#161B22")

    bars = ax.bar(labels, values, color=colors, width=0.5, alpha=0.85)

    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.2,
                f"{val:.2f}", ha="center", va="bottom",
                color="white", fontsize=9)

    ax.set_title(f"Propagation Metrics — {metrics['info_id']}",
                 color="white", fontsize=13)
    ax.set_ylabel("Value (Clustering & Bot×10 for scale)", color="#AAAAAA")
    ax.tick_params(colors="#AAAAAA")
    for spine in ax.spines.values():
        spine.set_edgecolor("#333333")
    ax.grid(axis="y", alpha=0.2, color="#555555")

    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close()
    print(f"Metrics bar chart saved to: {save_path}")


def plot_risk_summary(summary: dict, save_path: str = "storage/risk_summary.png"):
    """
    Pie chart of HIGH / MEDIUM / LOW risk distribution.
    """
    labels = ["HIGH RISK", "MEDIUM RISK", "LOW RISK"]
    values = [summary["high_risk"], summary["medium_risk"], summary["low_risk"]]
    colors = ["#F44336", "#FF9800", "#4CAF50"]

    # Remove zero slices
    filtered = [(l, v, c) for l, v, c in zip(labels, values, colors) if v > 0]
    if not filtered:
        return
    labels, values, colors = zip(*filtered)

    fig, ax = plt.subplots(figsize=(7, 7))
    fig.patch.set_facecolor("#0D1117")
    ax.set_facecolor("#0D1117")

    wedges, texts, autotexts = ax.pie(
        values, labels=labels, colors=colors,
        autopct="%1.0f%%", startangle=140,
        textprops={"color": "white", "fontsize": 11},
        wedgeprops={"edgecolor": "#0D1117", "linewidth": 2}
    )
    for at in autotexts:
        at.set_color("white")
        at.set_fontsize(12)

    ax.set_title("Risk Level Distribution", color="white", fontsize=14)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close()
    print(f"Risk summary chart saved to: {save_path}")