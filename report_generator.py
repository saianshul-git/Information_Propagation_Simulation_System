import os
from datetime import datetime


def generate_report(summary: dict, output_path: str = "storage/report.txt"):
    """
    Generates a plain-text report from the analysis summary.
    Saves it to output_path.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    lines = []
    lines.append("=" * 60)
    lines.append("  MISINFORMATION PROPAGATION ANALYSIS REPORT")
    lines.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"Total information items analysed : {summary['total_info_items']}")
    lines.append(f"HIGH RISK items                  : {summary['high_risk']}")
    lines.append(f"MEDIUM RISK items                : {summary['medium_risk']}")
    lines.append(f"LOW RISK items                   : {summary['low_risk']}")
    lines.append("")
    lines.append("-" * 60)

    for result in summary["results"]:
        lines.append(f"\nInfo ID    : {result['info_id']}")
        lines.append(f"Risk Level : {result['risk_level']}  (score={result['score']})")
        lines.append("Reasons    :")
        for reason in result["reasons"]:
            lines.append(f"  • {reason}")
        m = result["metrics"]
        lines.append("Metrics    :")
        lines.append(f"  Speed     = {m['spread_speed']:.2f} shares/step")
        lines.append(f"  Reach     = {m['reach']} users")
        lines.append(f"  Depth     = {m['depth']}")
        lines.append(f"  Clustering= {m['clustering']:.4f}")
        lines.append(f"  Bot Ratio = {m['bot_ratio']:.4f}")
        lines.append(f"  Events    = {m['total_events']}")
        lines.append("-" * 60)

    report_text = "\n".join(lines)

    with open(output_path, "w") as f:
        f.write(report_text)

    print(f"Report saved to: {output_path}")
    return report_text