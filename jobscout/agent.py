"""Claude-powered fit analysis and outreach drafting.

Design notes:
- The full profile corpus lives in the SYSTEM prompt with cache_control, so it is
  byte-stable across calls and served from the prompt cache on repeat requests
  (big win during eval runs).
- BM25-retrieved chunks go in the USER message as "most relevant experience"
  highlights — retrieval focuses the model without breaking the cached prefix.
- Structured outputs via client.messages.parse() guarantee a valid FitReport.
"""

from __future__ import annotations

import anthropic

from .corpus import Retriever, full_corpus_text
from .schemas import FitReport, OutreachMessage

DEFAULT_MODEL = "claude-opus-4-8"

RUBRIC = """You are a rigorous, honest technical recruiter screening roles FOR the
candidate whose full profile is provided below. Your job is to protect the
candidate's time: say "skip" when a role is a bad bet, even if keywords overlap.

Verdicts:
- strong: at-level (stated minimum <= ~3 years or "3+"), core stack matches, and
  the role's actual identity overlaps the candidate's scarce strengths
  (event streaming/Kafka, ad-tech, internal AI tooling, full-stack React/TS).
- medium: a genuine reach (up to ~2 years over the candidate's experience) or one
  significant gap, but strong thematic alignment worth an application.
- skip: any hard wall applies — 5+ year minimums, hard CS-degree requirement,
  role identity the candidate cannot claim (open-source community leadership,
  design portfolio, "must have shipped production LLM products", PM track),
  or the role pays below the candidate's floor.

Rules:
- Keyword overlap is NOT fit. Ask what the role is fundamentally about.
- Ground every reason in the profile; never invent experience.
- Years floors are real: treat "5+ years required" as a wall, not a suggestion.
- Nice-to-haves are not walls; note them as gaps instead.
- score: 0-100 calibrated so strong>=70, medium 40-69, skip<40."""

OUTREACH_RULES = """Draft outreach using the templates and metric bank in the
profile. Rules: role name in the first sentence; exactly one metric; no em-dashes;
no coffee-chat ask; include the lookup footer with [email] left as a placeholder;
keep it under 120 words; sound like a person, not a cover letter."""


def _client() -> anthropic.Anthropic:
    # Zero-arg: resolves ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN, or an
    # `ant auth login` profile.
    return anthropic.Anthropic()


def _system_blocks() -> list[dict]:
    return [
        {"type": "text", "text": RUBRIC},
        {
            "type": "text",
            "text": "CANDIDATE PROFILE:\n\n" + full_corpus_text(),
            "cache_control": {"type": "ephemeral"},
        },
    ]


def _user_prompt(jd_text: str, retriever: Retriever) -> str:
    highlights = "\n\n".join(c.render() for c in retriever.top(jd_text, k=5))
    return (
        "JOB DESCRIPTION:\n\n"
        + jd_text.strip()[:12000]
        + "\n\nMOST RELEVANT CANDIDATE EXPERIENCE (BM25-retrieved):\n\n"
        + (highlights or "(no strong lexical matches — rely on the full profile)")
        + "\n\nAnalyze fit and produce a FitReport."
    )


def analyze_fit(
    jd_text: str,
    model: str = DEFAULT_MODEL,
    retriever: Retriever | None = None,
) -> tuple[FitReport, anthropic.types.Usage]:
    retriever = retriever or Retriever()
    client = _client()
    response = client.messages.parse(
        model=model,
        max_tokens=4096,
        thinking={"type": "adaptive"},
        system=_system_blocks(),
        messages=[{"role": "user", "content": _user_prompt(jd_text, retriever)}],
        output_format=FitReport,
    )
    return response.parsed_output, response.usage


def draft_outreach(
    jd_text: str,
    audience: str,
    fit: FitReport | None = None,
    model: str = DEFAULT_MODEL,
) -> OutreachMessage:
    client = _client()
    fit_context = (
        f"\n\nFIT ANALYSIS: verdict={fit.verdict}, best metric line: {fit.best_metric_line}"
        if fit
        else ""
    )
    response = client.messages.parse(
        model=model,
        max_tokens=2048,
        thinking={"type": "adaptive"},
        system=_system_blocks(),
        messages=[
            {
                "role": "user",
                "content": OUTREACH_RULES
                + f"\n\nAUDIENCE: {audience}\n\nJOB DESCRIPTION:\n\n"
                + jd_text.strip()[:8000]
                + fit_context,
            }
        ],
        output_format=OutreachMessage,
    )
    return response.parsed_output


def dry_run_prompt(jd_text: str, retriever: Retriever | None = None) -> str:
    """Assemble and return the prompts without calling the API."""
    retriever = retriever or Retriever()
    system = "\n\n---\n\n".join(b["text"] for b in _system_blocks())
    return (
        "=== SYSTEM (cached block marked) ===\n"
        + system[:2000]
        + f"\n... [{len(system)} chars total; corpus block has cache_control]\n\n"
        + "=== USER ===\n"
        + _user_prompt(jd_text, retriever)[:3000]
    )
