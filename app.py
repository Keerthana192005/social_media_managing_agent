"""Demo runner for the Social Media Manager Agent"""
import json
from pathlib import Path

from agent.analytics_agent import analyze_post_history
from agent.content_agent import generate_post
from agent.scheduler_agent import recommend_best_time


ROOT = Path(__file__).parent


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def run_demo():
    audience = load_json(ROOT / "data" / "audience_insights.json")
    history = load_json(ROOT / "data" / "post_history.json")

    analytics = analyze_post_history(history)

    # choose mood from analytics sentiment (simple mapping)
    mood_map = {"positive": "friendly", "neutral": "professional", "negative": "promotional"}
    mood = mood_map.get(analytics.get("sentiment", "neutral"), "friendly")

    content = generate_post(audience, history, mood=mood)
    schedule = recommend_best_time(audience, history)

    output = {
        "audience": audience,
        "analytics": analytics,
        "content": content,
        "schedule": schedule,
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run_demo()
