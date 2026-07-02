"""Eval harness: run fit analysis against hand-graded roles, score accuracy.

Ground truth comes from real screening decisions made during an actual job
search (June 2026): each role in evals/roles/ was read in full and hand-labeled
strong / medium / skip before this tool existed.
"""

from __future__ import annotations

import time
from collections import Counter
from pathlib import Path

import yaml

from .agent import analyze_fit
from .corpus import Retriever

EVALS_DIR = Path(__file__).resolve().parent.parent / "evals"

LABELS = ["strong", "medium", "skip"]


def load_cases(limit: int | None = None) -> list[dict]:
    cases = []
    for path in sorted((EVALS_DIR / "roles").glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        _, fm, body = raw.split("---", 2)
        meta = yaml.safe_load(fm)
        meta["jd"] = body.strip()
        meta["id"] = path.stem
        cases.append(meta)
    return cases[:limit] if limit else cases


def run(limit: int | None = None, model: str | None = None) -> dict:
    from .agent import DEFAULT_MODEL

    cases = load_cases(limit)
    retriever = Retriever()
    results = []
    cache_reads = 0

    print(f"Running {len(cases)} eval cases (model: {model or DEFAULT_MODEL})\n")
    for case in cases:
        t0 = time.time()
        fit, usage = analyze_fit(
            case["jd"], model=model or DEFAULT_MODEL, retriever=retriever
        )
        elapsed = time.time() - t0
        ok = fit.verdict == case["label"]
        cache_reads += getattr(usage, "cache_read_input_tokens", 0) or 0
        results.append({"case": case, "fit": fit, "ok": ok})
        mark = "PASS" if ok else "MISS"
        print(
            f"  [{mark}] {case['id']:<28} truth={case['label']:<7} "
            f"got={fit.verdict:<7} score={fit.score:<3} ({elapsed:.1f}s)"
        )

    n = len(results)
    correct = sum(r["ok"] for r in results)
    # adjacent misses (strong<->medium, medium<->skip) are less bad than
    # polar misses (strong<->skip)
    polar = sum(
        1
        for r in results
        if not r["ok"]
        and {r["fit"].verdict, r["case"]["label"]} == {"strong", "skip"}
    )
    confusion = Counter(
        (r["case"]["label"], r["fit"].verdict) for r in results
    )

    print(f"\nAccuracy: {correct}/{n} ({correct / n:.0%})")
    print(f"Polar misses (strong<->skip): {polar}")
    print(f"Cache read tokens across run: {cache_reads:,}")
    print("\nConfusion (truth -> predicted):")
    for truth in LABELS:
        row = "  ".join(f"{confusion.get((truth, p), 0):>3}" for p in LABELS)
        print(f"  {truth:<7} {row}")
    print(f"          {'  '.join(f'{p:>3}' for p in LABELS)}")

    return {"n": n, "correct": correct, "polar": polar, "results": results}
