"""Structured output schemas for fit analysis."""

from __future__ import annotations

from typing import List, Literal

from pydantic import BaseModel

Verdict = Literal["strong", "medium", "skip"]


class FitReport(BaseModel):
    company: str
    role_title: str
    verdict: Verdict
    score: int  # 0-100
    summary: str  # 2-3 sentence plain-language assessment
    reasons_for: List[str]  # concrete matches, grounded in the candidate profile
    gaps: List[str]  # honest gaps and walls (years floor, degree, domain)
    keywords_missing: List[str]  # JD keywords absent from the resume
    best_metric_line: str  # the single strongest metric line for outreach
    recommended_action: str  # apply now / apply with tailoring X / skip because Y


class OutreachMessage(BaseModel):
    audience: Literal["recruiter", "alum", "manager"]
    subject: str
    body: str
