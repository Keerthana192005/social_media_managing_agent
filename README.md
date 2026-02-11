# Social Media Manager Agent 🤖📱

An autonomous AI agent that analyzes audience insights and content history to generate, optimize, and schedule social media posts.

## 🚀 Features
- Audience insight compression
- Content performance analysis
- AI-generated post ideas (rule-based prototype)
- Best-time post scheduling
- Engagement prediction (rule-based)

## 🧠 Agent Architecture
- Content Agent – generates captions & hashtags (`agent/content_agent.py`)
- Analytics Agent – analyzes past engagement (`agent/analytics_agent.py`)
- Scheduler Agent – recommends posting time (`agent/scheduler_agent.py`)

## 🗂 Data Used
- Mock audience demographics (`data/audience_insights.json`)
- Historical post engagement data (`data/post_history.json`)

## 🛠 Tech Stack
- Python
- (Optional) OpenAI / LLM API
- JSON for data storage

## ▶ How It Works
1. Load audience insights
2. Analyze past post performance
3. Generate optimized content
4. Suggest posting schedule

## 🧪 Example Output
- Caption
- Hashtags
- Best time to post
- Expected engagement score

## 📌 Future Improvements
- Real social media API integration
- Multi-platform support
- Dashboard UI

## ▶ Quick Start
1. Create a virtualenv and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

2. Run the demo:

```bash
python app.py
```
