## Architecture

The project uses a simple agent-based structure:

- `Content Agent` — creates captions and hashtags from audience signals and past high-performing posts.
- `Analytics Agent` — computes aggregate engagement metrics and a naive sentiment signal.
- `Scheduler Agent` — recommends posting windows using audience active hours.

Each agent is intentionally small and testable; swapping in an LLM or real-time analytics later is straightforward.
