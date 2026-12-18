"""ARA 1826 — Hiking Transport Planner. Pure domain core, standard library only."""
import math

AGENT = "ara1826"
PORT = 18260
DEMO = {'hike_hours': 5.5, 'buffer_min': 45, 'options': [{'name': 'Shuttle do Parque', 'mode': 'shuttle', 'distance_km': 38, 'travel_min': 55, 'depart_min': 390, 'last_return_min': 1020, 'cost': 40}, {'name': 'Ônibus Rural', 'mode': 'bus', 'distance_km': 44, 'travel_min': 80, 'depart_min': 420, 'last_return_min': 960, 'cost': 18}, {'name': 'Carro Alugado', 'mode': 'car', 'distance_km': 36, 'travel_min': 45, 'depart_min': 360, 'last_return_min': 1200, 'cost': 150}, {'name': 'Táxi Local', 'mode': 'taxi', 'distance_km': 36, 'travel_min': 50, 'depart_min': 480, 'last_return_min': 900, 'cost': 110}]}

def _num(obj, key):
    try:
        v = float(obj[key])
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"missing or invalid number: {key}")
    if not math.isfinite(v):
        raise ValueError(f"not finite: {key}")
    return v

def _clean(v):
    return int(v) if float(v) == int(v) else round(float(v), 2)

def _warn(warnings, code):
    if code not in warnings:
        warnings.append(code)

def _hhmm(minutes):
    m = int(round(minutes)) % (24 * 60)
    return f"{m // 60:02d}:{m % 60:02d}"

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    hike = _num(data, "hike_hours"); buffer_min = _num(data, "buffer_min")
    if hike <= 0 or buffer_min < 0:
        raise ValueError("hike_hours must be positive and buffer_min non-negative")
    options = data.get("options")
    if not isinstance(options, list) or not options:
        raise ValueError("options must be a non-empty list")
    rows, warnings = [], []
    for o in options:
        travel = _num(o, "travel_min"); depart = _num(o, "depart_min")
        last = _num(o, "last_return_min"); cost = _num(o, "cost")
        _num(o, "distance_km")
        if travel < 0 or cost < 0 or not (0 <= depart < 1440) or not (0 <= last < 1440):
            raise ValueError("option times/cost out of range")
        arrival = depart + travel
        margin = last - (arrival + hike * 60 + buffer_min)
        feasible = margin >= 0
        if arrival > 600: _warn(warnings, "w_late_start")
        if feasible and margin < 30: _warn(warnings, "w_tight_return")
        rows.append({"name": str(o.get("name", "?")), "mode": str(o.get("mode", "?")),
                     "arrival": _hhmm(arrival), "arrival_min": _clean(arrival),
                     "return_margin_min": _clean(margin), "cost": _clean(cost),
                     "status": "feasible" if feasible else "blocked",
                     "_score": margin - 2 * cost - 0.5 * travel})
    feas = [r for r in rows if r["status"] == "feasible"]
    if feas:
        best = max(feas, key=lambda r: r["_score"]); best["status"] = "best"
        verdict = "caution" if warnings else "feasible"
    else:
        _warn(warnings, "w_no_feasible"); verdict = "none_feasible"
    rows.sort(key=lambda r: (r["status"] == "blocked", -r["_score"]))
    for r in rows: del r["_score"]
    metrics = [
        {"key": "feasible", "value": len(feas), "unit": ""},
        {"key": "best_margin_min", "value": _clean(max((r["return_margin_min"] for r in feas), default=0)), "unit": "min"},
        {"key": "cheapest_feasible", "value": _clean(min((r["cost"] for r in feas), default=0)), "unit": ""},
        {"key": "earliest_arrival_min", "value": _clean(min(r["arrival_min"] for r in rows)), "unit": "min"}]
    for r in rows: del r["arrival_min"]
    return {"agent": AGENT, "verdict": verdict, "metrics": metrics,
            "warnings": warnings, "rows": rows}


def chart_svg(result=None):
    """Deterministic bar chart of the demo rows (return_margin_min)."""
    result = result or analyze(DEMO)
    rows = result["rows"]; field = "return_margin_min"
    vals = [float(r[field]) for r in rows]
    lo = min(0.0, min(vals)); hi = max(vals) if max(vals) > lo else lo + 1
    W, H, base, top = 920, 480, 400, 70
    zero_y = base - (0 - lo) / (hi - lo) * (base - top)
    bw = min(110, (W - 140) // max(1, len(rows)) - 24)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
             f'<rect width="{W}" height="{H}" fill="#0a1220"/>',
             f'<text x="46" y="44" font-family="sans-serif" font-size="26" font-weight="bold" fill="#eef6ff">ARA 1826 — Return margin per option (min)</text>',
             f'<line x1="46" y1="{zero_y:.1f}" x2="{W-40}" y2="{zero_y:.1f}" stroke="#ffffff" stroke-opacity=".35"/>']
    for i, (r, v) in enumerate(zip(rows, vals)):
        x = 70 + i * ((W - 140) // max(1, len(rows)))
        y = base - (v - lo) / (hi - lo) * (base - top)
        y0, y1 = min(y, zero_y), max(y, zero_y)
        parts.append(f'<rect x="{x}" y="{y0:.1f}" width="{bw}" height="{max(3, y1-y0):.1f}" rx="10" fill="#a3e635"/>')
        parts.append(f'<text x="{x+bw/2:.0f}" y="{y0-10:.1f}" text-anchor="middle" font-family="sans-serif" font-size="19" font-weight="bold" fill="#eef6ff">{v:g}</text>')
        name = str(r["name"])[:18].replace("&", "&amp;").replace("<", "&lt;")
        parts.append(f'<text x="{x+bw/2:.0f}" y="{base+30}" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#b9d2ea">{name}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
