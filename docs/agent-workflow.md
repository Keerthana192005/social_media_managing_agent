## Agent Workflow

1. Input audience data (`data/audience_insights.json`)
2. Compress insights (top interests, active hours)
3. Analyze past post performance (`data/post_history.json`)
4. Generate content ideas and captions with a selected tone
5. Rank content by engagement probability (simple heuristics)
6. Output schedule + caption

This doc explains the simple flow used by the demo runner `app.py`.
