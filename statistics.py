def classify_risk(metrics: dict) -> dict:
    """
    Takes a metrics dict from MetricsEngine.compute_all()
    and returns a risk classification with explanation.

    Rules:
    - HIGH RISK  : speed > 5 OR bot_ratio > 0.4 OR reach > 30
    - MEDIUM RISK: speed > 2 OR bot_ratio > 0.2 OR reach > 15
    - LOW RISK   : everything else
    """
    speed     = metrics.get("spread_speed", 0)
    bot_ratio = metrics.get("bot_ratio", 0)
    reach     = metrics.get("reach", 0)
    clustering= metrics.get("clustering", 0)
    depth     = metrics.get("depth", 0)

    reasons = []
    score = 0

    if speed > 5:
        reasons.append(f"Very fast spread ({speed:.1f} shares/step)")
        score += 3
    elif speed > 2:
        reasons.append(f"Moderately fast spread ({speed:.1f} shares/step)")
        score += 1

    if bot_ratio > 0.4:
        reasons.append(f"High bot activity ({bot_ratio*100:.0f}% of shares)")
        score += 3
    elif bot_ratio > 0.2:
        reasons.append(f"Some bot activity ({bot_ratio*100:.0f}% of shares)")
        score += 1

    if reach > 30:
        reasons.append(f"Very wide reach ({reach} users)")
        score += 2
    elif reach > 15:
        reasons.append(f"Moderate reach ({reach} users)")
        score += 1

    if clustering > 0.5:
        reasons.append(f"Echo chamber detected (clustering={clustering:.2f})")
        score += 2

    if depth > 5:
        reasons.append(f"Deep propagation chain (depth={depth})")
        score += 1

    if score >= 5:
        risk_level = "HIGH RISK"
    elif score >= 2:
        risk_level = "MEDIUM RISK"
    else:
        risk_level = "LOW RISK"

    return {
        "info_id":    metrics["info_id"],
        "risk_level": risk_level,
        "score":      score,
        "reasons":    reasons if reasons else ["Normal propagation behaviour"],
        "metrics":    metrics,
    }


def summarize(all_results: list[dict]) -> dict:
    """
    Takes a list of classify_risk results and produces a summary.
    """
    high   = sum(1 for r in all_results if r["risk_level"] == "HIGH RISK")
    medium = sum(1 for r in all_results if r["risk_level"] == "MEDIUM RISK")
    low    = sum(1 for r in all_results if r["risk_level"] == "LOW RISK")

    return {
        "total_info_items": len(all_results),
        "high_risk":   high,
        "medium_risk": medium,
        "low_risk":    low,
        "results":     all_results,
    }