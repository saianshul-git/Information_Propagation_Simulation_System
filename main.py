"""
main.py — Runs the complete misinformation propagation simulation pipeline.

Flow:
  Person A: Create network → Generate events
  Person B: Ingest events → Track propagation → Compute metrics
  Person C: Classify risk → Generate report
  Person D: Save/load all data
  Person E: Generate charts (dashboard launched separately)
"""

import os

# ── Person A: Simulation ──────────────────────────────────────────
print("\n" + "="*55)
print("  STAGE 1: Building Social Network (Person A)")
print("="*55)

from simulation.network import create_network, get_adjacency, get_user_types
from simulation.event_generator import generate_events

G         = create_network(num_users=60, seed=42)
adjacency = get_adjacency(G)
user_types= get_user_types(G)

print(f"Network created: {G.number_of_nodes()} users, {G.number_of_edges()} connections")

# Generate events for 3 different information items
all_events = []
info_configs = [
    {"info_id": "info_HEALTH",   "origin": 0,  "steps": 12},
    {"info_id": "info_POLITICS", "origin": 5,  "steps": 10},
    {"info_id": "info_FINANCE",  "origin": 15, "steps": 8},
]

for cfg in info_configs:
    evts = generate_events(G,
                           info_id=cfg["info_id"],
                           origin_node=cfg["origin"],
                           steps=cfg["steps"])
    all_events.extend(evts)
    print(f"  {cfg['info_id']}: {len(evts)} share events generated")

print(f"\nTotal events: {len(all_events)}")


# ── Person D: Save events ─────────────────────────────────────────
print("\n" + "="*55)
print("  STAGE 2: Saving Events (Person D)")
print("="*55)

from storage.data_handler import save_events, save_results
save_events(all_events)


# ── Person B: Propagation tracking + metrics ──────────────────────
print("\n" + "="*55)
print("  STAGE 3: Tracking Propagation & Computing Metrics (Person B)")
print("="*55)

from propagation.state_manager import PropagationState
from propagation.tracker import PropagationTracker
from propagation.metrics import MetricsEngine

state   = PropagationState()
tracker = PropagationTracker(state)
metrics = MetricsEngine(state)

tracker.ingest_all(all_events)
print(f"Ingested {len(all_events)} events into propagation state.")

all_metrics = {}
for cfg in info_configs:
    iid = cfg["info_id"]
    m   = metrics.compute_all(iid, adjacency)
    all_metrics[iid] = m
    print(f"\n  [{iid}]")
    print(f"    Speed     : {m['spread_speed']:.2f}")
    print(f"    Reach     : {m['reach']}")
    print(f"    Depth     : {m['depth']}")
    print(f"    Bot Ratio : {m['bot_ratio']:.2%}")
    print(f"    Events    : {m['total_events']}")


# ── Person C: Risk analysis + report ─────────────────────────────
print("\n" + "="*55)
print("  STAGE 4: Risk Analysis & Report (Person C)")
print("="*55)

from analysis.statistics import classify_risk, summarize
from analysis.report_generator import generate_report

risk_results = [classify_risk(m) for m in all_metrics.values()]
summary      = summarize(risk_results)

print(f"\nRisk Summary:")
print(f"  HIGH RISK   : {summary['high_risk']}")
print(f"  MEDIUM RISK : {summary['medium_risk']}")
print(f"  LOW RISK    : {summary['low_risk']}")

for r in risk_results:
    print(f"\n  {r['info_id']} → {r['risk_level']} (score={r['score']})")
    for reason in r["reasons"]:
        print(f"    • {reason}")

report_text = generate_report(summary, "storage/report.txt")


# ── Person D: Save analysis results ──────────────────────────────
save_results(summary)


# ── Person E: Generate all charts ────────────────────────────────
# print("\n" + "="*55)
# print("  STAGE 5: Generating Charts (Person E)")
# print("="*55)

# from visualization.graph_plotter import plot_network
# from visualization.metrics_plotter import (plot_spread_timeline,
#                                             plot_metrics_bar,
#                                             plot_risk_summary)

# # Use first info_id for detailed charts
# first_id  = info_configs[0]["info_id"]
# first_m   = all_metrics[first_id]

# # All users who received any information
# all_reached = set()
# for iid in all_metrics:
#     all_reached.update(state.reached[iid])

# plot_network(G, reached_users=all_reached,
#              title="Misinformation Propagation Network",
#              save_path="storage/network_plot.png")

# plot_spread_timeline(first_m["per_step"],
#                      info_id=first_id,
#                      save_path="storage/timeline_plot.png")

# plot_metrics_bar(first_m,
#                  save_path="storage/metrics_bar.png")

# plot_risk_summary(summary,
#                   save_path="storage/risk_summary.png")


# # ── Done ──────────────────────────────────────────────────────────
# print("\n" + "="*55)
# print("  ✅  PIPELINE COMPLETE")
# print("="*55)
# print("\nFiles generated in storage/:")
# for f in os.listdir("storage"):
#     size = os.path.getsize(f"storage/{f}")
#     print(f"  {f:<30} {size:>8} bytes")

# print("\n📊 To launch the dashboard, run:")
# print("   streamlit run visualization/app.py")
# print()
# ── Person E: Generate all charts ────────────────────────────────
print("\n" + "="*55)
print("  STAGE 5: Generating Charts (Person E)")
print("="*55)

from visualization.graph_plotter import plot_network
from visualization.metrics_plotter import (
    plot_spread_timeline,
    plot_metrics_bar,
    plot_risk_summary
)

# Generate charts for EACH info item separately
for cfg in info_configs:

    info_id = cfg["info_id"]
    m       = all_metrics[info_id]

    print(f"  Generating charts for {info_id}...")

    # Users reached for this specific info_id
    reached_users = state.reached[info_id]

    plot_network(
        G,
        reached_users=reached_users,
        title=f"Propagation Network — {info_id}",
        save_path=f"storage/network_plot_{info_id}.png"
    )

    plot_spread_timeline(
        m["per_step"],
        info_id=info_id,
        save_path=f"storage/timeline_plot_{info_id}.png"
    )

    plot_metrics_bar(
        m,
        save_path=f"storage/metrics_bar_{info_id}.png"
    )

for r in risk_results:

    info_id = r["info_id"]

    single_summary = {
        "high_risk": 1 if "HIGH" in r["risk_level"] else 0,
        "medium_risk": 1 if "MEDIUM" in r["risk_level"] else 0,
        "low_risk": 1 if "LOW" in r["risk_level"] else 0,
    }

    plot_risk_summary(
        single_summary,
        save_path=f"storage/risk_summary_{info_id}.png"
    )

# Risk summary chart (only once)
# plot_risk_summary(
#     summary,
#     save_path="storage/risk_summary.png"
# )