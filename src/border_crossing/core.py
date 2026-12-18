"""Core scoring for ARA 1870 Border Crossing Planner (stdlib only)."""
import json

FIELDS = [{"key": "passportMonths", "unit": "mo", "min": 0, "max": 120, "default": 36, "weight": 25, "mode": "high", "lo": 6, "hi": 24}, {"key": "documents", "unit": "docs", "min": 0, "max": 12, "default": 5, "weight": 25, "mode": "high", "lo": 2, "hi": 6}, {"key": "queueMin", "unit": "min", "min": 0, "max": 600, "default": 60, "weight": 20, "mode": "low", "lo": 20, "hi": 180}, {"key": "bufferMin", "unit": "min", "min": 0, "max": 600, "default": 120, "weight": 20, "mode": "high", "lo": 30, "hi": 120}, {"key": "insuranceDays", "unit": "days", "min": 0, "max": 365, "default": 30, "weight": 10, "mode": "high", "lo": 0, "hi": 30}]
DEMO = [{"name": "Rio Azul Bridge", "values": {"passportMonths": 48, "documents": 6, "queueMin": 25, "bufferMin": 150, "insuranceDays": 45}}, {"name": "Sierra Pass Post", "values": {"passportMonths": 18, "documents": 5, "queueMin": 70, "bufferMin": 90, "insuranceDays": 20}}, {"name": "Coastal Gate", "values": {"passportMonths": 60, "documents": 6, "queueMin": 15, "bufferMin": 180, "insuranceDays": 60}}, {"name": "Desert Line Post", "values": {"passportMonths": 8, "documents": 3, "queueMin": 160, "bufferMin": 40, "insuranceDays": 0}}, {"name": "Forest Checkpoint", "values": {"passportMonths": 30, "documents": 4, "queueMin": 95, "bufferMin": 60, "insuranceDays": 15}}, {"name": "Twin Cities Gate", "values": {"passportMonths": 42, "documents": 6, "queueMin": 40, "bufferMin": 120, "insuranceDays": 30}}]

def _round2(x):
    return round(x + 1e-9, 2)

def band_of(score):
    return "excellent" if score >= 85 else "good" if score >= 70 else "watch" if score >= 50 else "risky"

def _component(f, v):
    if f["mode"] == "high":
        t = (v - f["lo"]) / (f["hi"] - f["lo"])
    elif f["mode"] == "low":
        t = (f["hi"] - v) / (f["hi"] - f["lo"])
    elif f["lo"] <= v <= f["hi"]:
        t = 1.0
    elif v < f["lo"]:
        t = 1 - (f["lo"] - v) / (abs(f["lo"]) * 0.8 + 10)
    else:
        t = 1 - (v - f["hi"]) / (abs(f["hi"]) * 0.8 + 10)
    return _round2(max(0.0, min(1.0, t)) * f["weight"])

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("invalid_input")
    values = {}
    for f in FIELDS:
        v = data.get(f["key"])
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            raise ValueError("missing_or_invalid:" + f["key"])
        if v < f["min"] or v > f["max"]:
            raise ValueError("out_of_range:" + f["key"])
        values[f["key"]] = v
    components = [{"key": f["key"], "points": _component(f, values[f["key"]]), "max": f["weight"]} for f in FIELDS]
    score = _round2(sum(c["points"] for c in components))
    passportMonths = values["passportMonths"]
    documents = values["documents"]
    queueMin = values["queueMin"]
    bufferMin = values["bufferMin"]
    insuranceDays = values["insuranceDays"]
    derived = [_round2(queueMin + 45), _round2(max(0, 6 - documents))]
    return {"score": score, "band": band_of(score), "components": components,
            "recommendations": [c["key"] for c in components if c["points"] < c["max"] * 0.6],
            "derived": derived, "input": values}

def demo():
    items = []
    for d in DEMO:
        r = analyze(d["values"])
        items.append({"name": d["name"], "score": r["score"], "band": r["band"],
                       "recommendations": r["recommendations"], "derived": r["derived"]})
    ordered = sorted(items, key=lambda i: -i["score"])
    bands = {"excellent": 0, "good": 0, "watch": 0, "risky": 0}
    for it in items:
        bands[it["band"]] += 1
    return {"items": items, "summary": {"count": len(items),
            "average": _round2(sum(i["score"] for i in items) / len(items)),
            "best": ordered[0]["name"], "bestScore": ordered[0]["score"],
            "worst": ordered[-1]["name"], "worstScore": ordered[-1]["score"], "bands": bands}}

def demo_text():
    d = demo(); s = d["summary"]
    lines = ["ARA 1870 Border Crossing Planner — demo (fictional data, 2026-12-18)",
             f"Items: {s['count']} · Average: {s['average']}/100 · Best: {s['best']} ({s['bestScore']}) · Worst: {s['worst']} ({s['worstScore']})",
             f"Bands: excellent {s['bands']['excellent']} · good {s['bands']['good']} · watch {s['bands']['watch']} · risky {s['bands']['risky']}"]
    lines += [f"  {it['name']} — {it['score']} {it['band']}" for it in d["items"]]
    worst = next(i for i in d["items"] if i["name"] == s["worst"])
    lines.append("Recommendations for worst: " + (", ".join(worst["recommendations"]) or "none"))
    return "\n".join(lines)

def grafico_svg():
    bars = []
    for i, it in enumerate(demo()["items"]):
        y = 90 + i * 64; w = round(it["score"] * 6.2)
        bars.append(f'<text x="40" y="{y+24}" font-family="sans-serif" font-size="19" fill="#e2e8f0">{it["name"]}</text>'
                    f'<rect x="40" y="{y+34}" width="620" height="16" rx="8" fill="#ffffff22"/>'
                    f'<rect x="40" y="{y+34}" width="{w}" height="16" rx="8" fill="#f87171"/>'
                    f'<text x="{52+w}" y="{y+48}" font-family="sans-serif" font-size="18" font-weight="bold" fill="#fbbf24">{it["score"]:.2f}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 520">'
            f'<rect width="900" height="520" fill="#140b10"/>'
            f'<text x="40" y="52" font-family="sans-serif" font-size="27" font-weight="bold" fill="#f8fafc">ARA 1870 · Border Crossing Planner</text>'
            + "".join(bars) + "</svg>\n")
