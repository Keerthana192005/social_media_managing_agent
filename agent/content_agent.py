"""Content Agent

Generates captions and hashtags from audience insights and post history.
This is a lightweight, rule-based stand-in for an LLM-based generator.
"""
from typing import Dict, List
import random


def _pick_template(tone: str) -> str:
    templates = {
        "friendly": [
            "Hey {audience}! {hook} {call_to_action}",
            "{hook} — {audience}, what do you think? {call_to_action}",
        ],
        "professional": [
            "{hook} — insights for {audience}. {call_to_action}",
            "Sharing {topic}: {hook}. {call_to_action}",
        ],
        "promotional": [
            "Limited time: {hook}. {call_to_action}",
            "{hook} — Grab yours today. {call_to_action}",
        ],
    }
    return random.choice(templates.get(tone, templates["friendly"]))


def generate_post(audience: Dict, history: List[Dict], mood: str = "friendly") -> Dict:
    """Generate a caption and hashtags.

    audience: parsed audience insights (dict)
    history: list of past posts
    mood: tone of voice: 'friendly'|'professional'|'promotional'

    Returns a dict with `caption`, `hashtags`, and `reason`.
    """
    top_interests = audience.get("top_interests", [])[:3]
    audience_label = audience.get("label", "friends")
    topic = top_interests[0] if top_interests else "something new"

    # simple hook selection based on recent performance
    recent_high = None
    if history:
        recent_high = max(history, key=lambda p: p.get("likes", 0))

    hook = recent_high["caption"] if recent_high and "caption" in recent_high else f"Discover {topic}"
    call_to_action = random.choice(["Share your thoughts below.", "Tap to learn more.", "Let us know your favorite!"])

    template = _pick_template(mood)
    caption = template.format(audience=audience_label, hook=hook, call_to_action=call_to_action, topic=topic)

    # hashtags: create from top interests + simple modifiers
    hashtags = [f"#{w.replace(' ', '')}" for w in top_interests]
    if not hashtags:
        hashtags = ["#social", "#update"]

    # trim to sensible number
    hashtags = hashtags[:6]

    return {
        "caption": caption,
        "hashtags": hashtags,
        "reason": f"Selected topic '{topic}' from audience interests; tone='{mood}'",
    }


if __name__ == "__main__":
    # quick manual demo
    demo = generate_post({"label": "farmers", "top_interests": ["organic", "irrigation"]}, [])
    print(demo)
