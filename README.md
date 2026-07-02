# jobscout

An agentic job-application copilot I built to run my own job search: paste a job
posting, get an honest fit verdict grounded in my actual experience, plus a
tailored outreach message. Built on the Claude API with retrieval, structured
outputs, prompt caching, and a real eval harness.

## Why

While applying to mid-level SWE roles I noticed LinkedIn's "you'd be a top
applicant" badge is keyword overlap, not fit — it flagged roles with 5+ year
minimums and design-portfolio requirements as great matches. I had been screening
roles by hand with consistent heuristics (years floors are walls, role identity
beats keyword overlap, lead with scarce skills). This tool encodes those
heuristics, and the hand-graded screening decisions became the eval set.

## How it works

```
job posting (URL / file / stdin)
        │
        ▼
  fetch.py ──► JD text
        │
        ▼
  corpus.py ─ BM25 retrieval over profile/*.md ──► top-k relevant experience
        │
        ▼
  agent.py ─ Claude (claude-opus-4-8)
        │     · rubric + FULL profile corpus in system prompt (cache_control →
        │       served from prompt cache on every call after the first)
        │     · retrieved chunks as highlights in the user message
        │     · structured outputs via client.messages.parse() → typed FitReport
        ▼
  verdict: strong / medium / skip + score, gaps, missing keywords,
  best metric line, recommended action
```

- **Retrieval**: BM25 (`rank_bm25`) over markdown chunks of my resume, extended
  stories, and outreach templates. Small corpus, honest retrieval.
- **Prompt caching**: the profile corpus is byte-stable in the system prompt with
  `cache_control`, so eval runs and repeated fits hit the cache (~90% input cost
  reduction after the first call).
- **Structured outputs**: Pydantic schemas (`FitReport`, `OutreachMessage`)
  validated by the API — no JSON parsing failures.
- **Evals**: 14 real roles I screened by hand in June 2026 (MongoDB, Reddit,
  Spotify, Netflix, Figma, DoorDash, ...), labeled strong/medium/skip *before*
  this tool existed. `jobscout eval` reports accuracy, polar misses
  (strong↔skip), and a confusion matrix.

## Usage

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...   # console.anthropic.com (or `ant auth login`)

# Fit analysis (URL, file, or stdin)
python -m jobscout.cli fit posting.txt
python -m jobscout.cli fit https://example.com/careers/role
pbpaste | python -m jobscout.cli fit -

# See the assembled prompt without spending tokens
python -m jobscout.cli fit posting.txt --dry-run

# Outreach drafts
python -m jobscout.cli outreach posting.txt --to recruiter
python -m jobscout.cli outreach posting.txt --to manager

# Run the eval set
python -m jobscout.cli eval
```

## Honest limitations

- The rubric is calibrated to one candidate (me); `profile/` is the swap point
  if you fork it.
- Many job boards block scraping (403) — the file/stdin path is the reliable one.
- 14 eval cases is a small set; it measures calibration drift, not ground truth.

## Built with

Python, Anthropic SDK (`claude-opus-4-8`, prompt caching, structured outputs,
adaptive thinking), rank-bm25, pydantic. Built with Claude Code as part of my
day-to-day agentic workflow.
