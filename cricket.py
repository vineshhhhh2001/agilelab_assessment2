from typing import List, Dict, Any


def compute_strike_rate(runs: int, balls: int) -> float:
    if balls <= 0:
        return 0.0
    return (runs / balls) * 100.0


def analyze_players(players: List[Dict[str, Any]]) -> Dict[str, Any]:
    # players: list of {"name": str, "runs": int, "balls": int, "wickets": int}
    for p in players:
        p.setdefault("runs", 0)
        p.setdefault("balls", 0)
        p.setdefault("wickets", 0)
        p["strike_rate"] = compute_strike_rate(int(p["runs"]), int(p["balls"]))

    orange_cap = max(players, key=lambda x: int(x["runs"])) if players else None
    purple_cap = max(players, key=lambda x: int(x["wickets"])) if players else None
    high_strike = [p for p in players if p["strike_rate"] > 150]
    ranked_by_runs = sorted(players, key=lambda x: int(x["runs"]), reverse=True)

    return {
        "players": players,
        "orange_cap": orange_cap,
        "purple_cap": purple_cap,
        "high_strike_rate": high_strike,
        "ranked_by_runs": ranked_by_runs,
    }


if __name__ == "__main__":
    sample = [
        {"name": "Alice", "runs": 300, "balls": 180, "wickets": 2},
        {"name": "Bob", "runs": 450, "balls": 250, "wickets": 1},
        {"name": "Charlie", "runs": 120, "balls": 70, "wickets": 10},
        {"name": "Daisy", "runs": 90, "balls": 55, "wickets": 8},
    ]
    report = analyze_players(sample)
    from pprint import pprint
    pprint(report)
