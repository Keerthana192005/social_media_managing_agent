"""Scheduler Agent

Recommends posting times from audience active hours and simple heuristics.
"""
from typing import Dict, List


def recommend_best_time(audience: Dict, history: List[Dict]) -> Dict:
    """Return a recommended posting slot.

    audience: contains `active_hours` like ["08:00-10:00", "18:00-20:00"]
    """
    active = audience.get("active_hours", [])
    timezone = audience.get("timezone", "UTC")

    if active:
        # pick the busiest slot heuristically (first one)
        best = active[0]
        return {"recommended_slot": best, "timezone": timezone, "reason": "Top active window"}

    # fallback
    return {"recommended_slot": "11:00-12:00", "timezone": timezone, "reason": "default midday"}


if __name__ == "__main__":
    print(recommend_best_time({"active_hours": ["07:00-09:00", "19:00-21:00"], "timezone": "UTC"}, []))
