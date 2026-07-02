"""jobscout CLI: fit analysis, outreach drafting, evals."""

from __future__ import annotations

import argparse
import sys


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="jobscout",
        description="Agentic job-application copilot: RAG fit analysis + outreach.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_fit = sub.add_parser("fit", help="Analyze fit for a job posting")
    p_fit.add_argument("source", help="URL, file path, or '-' for stdin")
    p_fit.add_argument("--model", default=None)
    p_fit.add_argument(
        "--dry-run", action="store_true", help="Show assembled prompt, no API call"
    )

    p_out = sub.add_parser("outreach", help="Draft an outreach message")
    p_out.add_argument("source", help="URL, file path, or '-' for stdin")
    p_out.add_argument(
        "--to",
        choices=["recruiter", "alum", "manager"],
        default="recruiter",
        dest="audience",
    )
    p_out.add_argument("--model", default=None)

    p_eval = sub.add_parser("eval", help="Run the graded eval set")
    p_eval.add_argument("--limit", type=int, default=None)
    p_eval.add_argument("--model", default=None)

    args = parser.parse_args()

    if args.command == "fit":
        from .agent import DEFAULT_MODEL, analyze_fit, dry_run_prompt
        from .fetch import fetch_text

        jd = fetch_text(args.source)
        if args.dry_run:
            print(dry_run_prompt(jd))
            return
        fit, usage = analyze_fit(jd, model=args.model or DEFAULT_MODEL)
        _print_fit(fit, usage)

    elif args.command == "outreach":
        from .agent import DEFAULT_MODEL, draft_outreach
        from .fetch import fetch_text

        jd = fetch_text(args.source)
        msg = draft_outreach(jd, args.audience, model=args.model or DEFAULT_MODEL)
        print(f"Subject: {msg.subject}\n\n{msg.body}")

    elif args.command == "eval":
        from .evals import run

        run(limit=args.limit, model=args.model)


def _print_fit(fit, usage) -> None:
    bar = "=" * 62
    print(bar)
    print(f"{fit.company} — {fit.role_title}")
    print(f"VERDICT: {fit.verdict.upper()}   score {fit.score}/100")
    print(bar)
    print(f"\n{fit.summary}\n")
    if fit.reasons_for:
        print("Why it fits:")
        for r in fit.reasons_for:
            print(f"  + {r}")
    if fit.gaps:
        print("\nGaps / walls:")
        for g in fit.gaps:
            print(f"  - {g}")
    if fit.keywords_missing:
        print(f"\nJD keywords missing from resume: {', '.join(fit.keywords_missing)}")
    print(f"\nBest metric line: {fit.best_metric_line}")
    print(f"Recommended action: {fit.recommended_action}")
    cached = getattr(usage, "cache_read_input_tokens", 0) or 0
    written = getattr(usage, "cache_creation_input_tokens", 0) or 0
    print(
        f"\n[tokens: {usage.input_tokens} in / {usage.output_tokens} out, "
        f"cache read {cached}, cache write {written}]"
    )


if __name__ == "__main__":
    sys.exit(main())
