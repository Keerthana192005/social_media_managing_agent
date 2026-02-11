"""Analytics Agent

Simple analysis over historical posts to surface engagement metrics and basic sentiment heuristic.
"""
from typing import List, Dict


def analyze_post_history(history: List[Dict]) -> Dict:
    """Return simple aggregated metrics from post history."""
    if not history:
        return {"avg_likes": 0, "avg_comments": 0, "top_tags": [], "sentiment": "neutral"}

    total_likes = sum(p.get("likes", 0) for p in history)
    total_comments = sum(p.get("comments", 0) for p in history)
    n = len(history)

    # tag frequency
    tag_counts = {}
    for p in history:
        for t in p.get("tags", []):
            tag_counts[t] = tag_counts.get(t, 0) + 1

    top_tags = sorted(tag_counts.keys(), key=lambda t: tag_counts[t], reverse=True)[:5]

    # naive sentiment: more comments than likes -> higher engagement tone
    sentiment = "neutral"
    if total_likes > 0 and (total_comments / max(total_likes, 1)) > 0.1:
        sentiment = "positive"

    return {
        "avg_likes": total_likes / n,
        "avg_comments": total_comments / n,
        "top_tags": top_tags,
        "sentiment": sentiment,
    }


if __name__ == "__main__":
    demo = analyze_post_history([
        {"likes": 10, "comments": 2, "tags": ["#organic"]},
        {"likes": 5, "comments": 0, "tags": ["#update"]},
    ])
    print(demo)
