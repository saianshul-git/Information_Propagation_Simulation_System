import streamlit as st
import json
import os
from PIL import Image

# ── Page config ───────────────────────────────────────────────────
st.set_page_config(
    page_title="Misinformation Propagation System",
    page_icon="🕸️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #0D1117; color: #E6EDF3; }
    .block-container { padding: 2rem 3rem; }
    h1, h2, h3 { color: #58A6FF; }
    .metric-card {
        background: #161B22;
        border: 1px solid #30363D;
        border-radius: 10px;
        padding: 1.2rem;
        text-align: center;
    }
    .risk-HIGH  { color: #F44336; font-weight: bold; font-size: 1.4rem; }
    .risk-MEDIUM{ color: #FF9800; font-weight: bold; font-size: 1.4rem; }
    .risk-LOW   { color: #4CAF50; font-weight: bold; font-size: 1.4rem; }
    .stMetric label { color: #8B949E !important; }
    .stMetric div   { color: #E6EDF3 !important; }
</style>
""", unsafe_allow_html=True)


# ── Load data ─────────────────────────────────────────────────────
@st.cache_data
def load_results():
    path = "storage/analysis_results.json"
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return json.load(f)

@st.cache_data
def load_events():
    path = "storage/event_log.json"
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return json.load(f)


def img(path):
    if os.path.exists(path):
        return Image.open(path)
    return None


# ── Header ────────────────────────────────────────────────────────
st.markdown("""
<h1 style='text-align:center; font-size:2.2rem;'>
🕸️ Misinformation Propagation Simulation System
</h1>
<p style='text-align:center; color:#8B949E; font-size:1rem;'>
Real-time graph-based behavioural analysis with explainable detection logic
</p>
<hr style='border-color:#30363D;'>
""", unsafe_allow_html=True)


# ── Load ─────────────────────────────────────────────────────────
results = load_results()
events  = load_events()

if results is None:
    st.error("⚠️  No analysis data found. Please run `python main.py` first.")
    st.stop()


# ── Sidebar ───────────────────────────────────────────────────────
st.sidebar.image("https://i.imgur.com/placeholder.png",
                 use_container_width=True, caption="") if False else None
st.sidebar.markdown("## 🔬 Simulation Info")
st.sidebar.markdown(f"**Total Events:** {len(events)}")
st.sidebar.markdown(f"**Info Items:** {results['total_info_items']}")
st.sidebar.markdown("---")
st.sidebar.markdown("### Risk Breakdown")
st.sidebar.markdown(f"🔴 HIGH RISK : **{results['high_risk']}**")
st.sidebar.markdown(f"🟠 MEDIUM    : **{results['medium_risk']}**")
st.sidebar.markdown(f"🟢 LOW RISK  : **{results['low_risk']}**")
st.sidebar.markdown("---")
st.sidebar.markdown("### Select Info Item")

info_ids    = [r["info_id"] for r in results["results"]]
selected_id = st.sidebar.selectbox("Info ID", info_ids)
selected    = next(r for r in results["results"] if r["info_id"] == selected_id)
m           = selected["metrics"]


# ── Top KPI row ───────────────────────────────────────────────────
st.markdown("## 📊 Key Metrics")
c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Spread Speed",  f"{m['spread_speed']:.2f}", "shares/step")
c2.metric("Reach",         f"{m['reach']}",            "users")
c3.metric("Depth",         f"{m['depth']}",            "hops")
c4.metric("Clustering",    f"{m['clustering']:.3f}",   "0–1")
c5.metric("Bot Ratio",     f"{m['bot_ratio']:.2%}",    "")
c6.metric("Total Events",  f"{m['total_events']}",     "")

# Risk badge
risk = selected["risk_level"].split()[0]  # HIGH / MEDIUM / LOW
st.markdown(f"""
<div style='text-align:center; margin:1rem 0;'>
    <span style='background:#161B22; border:1px solid #30363D;
                 border-radius:8px; padding:0.6rem 2rem;
                 font-size:1.5rem;'>
        Risk Level: <span class='risk-{risk}'>{selected['risk_level']}</span>
    </span>
</div>
""", unsafe_allow_html=True)

# Reasons
st.markdown("**Detection Reasons:**")
for reason in selected["reasons"]:
    st.markdown(f"- {reason}")

st.markdown("---")

# ── Charts row ────────────────────────────────────────────────────
st.markdown("## 📈 Visualizations")

col_left, col_right = st.columns(2)

with col_left:
    st.markdown("### Spread Timeline")
    # timeline_img = img("storage/timeline_plot.png")
    timeline_img = img(f"storage/timeline_plot_{selected_id}.png")
    if timeline_img:
        st.image(timeline_img, use_container_width=True)
    else:
        st.info("Timeline chart not found. Run main.py to generate.")

with col_right:
    st.markdown("### Metrics Comparison")
    # metrics_img = img("storage/metrics_bar.png")
    metrics_img = img(f"storage/metrics_bar_{selected_id}.png")
    if metrics_img:
        st.image(metrics_img, use_container_width=True)
    else:
        st.info("Metrics chart not found. Run main.py to generate.")

st.markdown("---")

# ── Network + Risk pie row ────────────────────────────────────────
col_net, col_pie = st.columns([2, 1])

with col_net:
    st.markdown("### Propagation Network Graph")
    # net_img = img("storage/network_plot.png")
    net_img = img(f"storage/network_plot_{selected_id}.png")
    if net_img:
        st.image(net_img, use_container_width=True)
    else:
        st.info("Network graph not found. Run main.py to generate.")

with col_pie:
    st.markdown("### Risk Distribution")
    # pie_img = img("storage/risk_summary.png")
    pie_img = img(f"storage/risk_summary_{selected_id}.png")
    if pie_img:
        st.image(pie_img, use_container_width=True)
    else:
        st.info("Risk chart not found. Run main.py to generate.")

st.markdown("---")

# ── Raw events table ──────────────────────────────────────────────
st.markdown("## 📋 Raw Event Log")
if events:
    import pandas as pd
    df = pd.DataFrame(events)
    df_filtered = df[df["info_id"] == selected_id] if "info_id" in df.columns else df
    st.dataframe(df_filtered.style.set_properties(
        **{"background-color": "#161B22", "color": "#E6EDF3"}),
        use_container_width=True, height=300)
else:
    st.info("No events logged.")

# ── All results table ─────────────────────────────────────────────
st.markdown("## 🧾 All Analysis Results")
import pandas as pd
rows = []
for r in results["results"]:
    rows.append({
        "Info ID":    r["info_id"],
        "Risk Level": r["risk_level"],
        "Score":      r["score"],
        "Speed":      r["metrics"]["spread_speed"],
        "Reach":      r["metrics"]["reach"],
        "Depth":      r["metrics"]["depth"],
        "Bot Ratio":  r["metrics"]["bot_ratio"],
        "Events":     r["metrics"]["total_events"],
    })
df_all = pd.DataFrame(rows)
st.dataframe(df_all, use_container_width=True)

st.markdown("""
<hr>
<p style='text-align:center; color:#555; font-size:0.8rem;'>
Misinformation Propagation Simulation System · Academic Prototype · 6th Semester Project
</p>
""", unsafe_allow_html=True)