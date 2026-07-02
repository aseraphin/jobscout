# Interview Notes: STAR Stories & Talking Points

Prepared answers grounded in real work. Used by retrieval to add depth to fit
analysis and outreach.

## STAR: Signal Labeling (ownership / 0-to-1)

Situation: Invoca's AI-generated signals lacked business context; CSMs and BI
couldn't tell lead signals from conversion signals across hundreds of customer
networks, making revenue reporting manual and inconsistent.
Task: build a way to classify signals platform-wide and backfill the history.
Action: designed and built the feature end-to-end. Wrote the Ruby tagging and
backfill script (iterated networks, detected dictionary fields, applied
lead/conversion tag logic), built the UI and workflow with Product and Design,
decided the backfill scope, coordinated timing around an unrelated production
deploy freeze, ran it in production, and did the post-launch analysis by network.
Result: tags grew from 407 to 956 (+135% customer-data contextualization),
~1,300 signals pre-tagged across 380 customer networks at GA. BI models and
Tableau dashboards switched from static Gainsight data to live platform tags with
zero manual effort ("that did all happen automagically"). CSMs adopted it for
customer reporting.

## STAR: Sev1 incident — EU reporting dashboards

Situation: EU customer dashboards stopped loading in production (Sev1).
Task: primary on-call; restore service and prevent recurrence.
Action: triaged from alerts, isolated the failure, applied the fix, verified
recovery, then ran the full Jeli incident lifecycle: timeline, blameless
postmortem, action items, follow-up report.
Result: service restored same day; postmortem action items shipped to prevent
recurrence. Overall on-call record: 3 Sev1s resolved, ~10 escalations.

## STAR: YouTube integration outage (Google, cross-team)

Situation: high-priority outage on a YouTube integration overnight.
Task: on-call engineer; restore an integration owned partly by another team.
Action: coordinated across teams in different time zones, identified the failing
integration point, drove mitigation under time pressure.
Result: service restored; documented the failure mode for the follow-up review.

## STAR: Data lineage / field referencing (scale)

Situation: schema and field changes in legacy Rails services regularly risked
breaking unknown downstream consumers.
Task: make dependencies visible before changes, not after incidents.
Action: built customer-data field-referencing across services; mapped every
reference into a queryable table.
Result: 7.8M references across 76.7k fields and 16 integration points (96%
concentrated in two referencer types), used to size and de-risk migrations.

## Interview answer: the 2023-2025 gap

"I was part of the 2023 layoffs. I took some intentional time to reset, and the
market was genuinely tough for a stretch. I used the time to go deep on modern
tooling — that's when AI-assisted development became core to how I work. I've
been back building at Invoca since April 2025, and it's been a strong year:
Kafka pipeline work at ~2M events/day, an AI tagging feature that lifted
customer-data contextualization 135%, and a Sev1 on-call record I'm proud of."

## Interview answer: why I'm looking

"Invoca has been great for ownership — I run features end-to-end. I'm looking for
a team operating at larger scale with stronger compensation, ideally remote, where
my streaming and ad-tech background compounds instead of being the ceiling."

## Talking points: AI-native workflow

Daily driver is Claude Code and Cursor: agentic workflows for migrations,
debugging, and scaffolding; prompt evaluation and iteration as a habit (this
repo's eval harness is the same discipline applied to my own job search). The
Signal Labeling backfill and its analysis were shipped with AI-assisted tooling
in the loop end to end.

## Target profile (for fit calibration)

- Level: mid-level / SWE II-III / associate. 3+ year requirements are at-level;
  5+ is a reach; treat hard 5+ floors as walls.
- Comp: meaningfully above $160k total; remote or NYC hybrid.
- Sweet spots: ads platforms (Reddit, Netflix, ex-Google Ads), streaming/data
  infra (MongoDB, Confluent, Datadog, Redpanda), internal AI tooling, fintech
  (Ramp, Brex; Goldman background), remote-first product companies (Atlassian,
  GitLab, Stripe, Vercel, Retool).
- Anti-patterns: PM-track roles, open-source-community roles, design-portfolio
  roles, "must have shipped production LLM products" (until this repo and Crowns
  ship), sub-$140k comp.
