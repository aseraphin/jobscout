# Extended Stories & Metric Bank

Deeper context behind the resume bullets. Used for retrieval when analyzing job fit
and drafting outreach.

## Metric Bank (one-liners for outreach)

- Streaming/infra roles: "I build on a Kafka pipeline processing ~2M events/day (p50 ~98ms), plus its observability: consumer lag, DLQ, Prometheus."
- AI/internal-tooling roles: "I built an AI signal-tagging feature end-to-end (Ruby, React) that lifted customer-data contextualization by 135% across 380 networks."
- Frontend/ads roles: "I shipped advertiser-facing features on the Google Ads Asset Library and build React/TypeScript tooling over large datasets at Invoca."

## Story: Signal Labeling (Invoca)

Owned end-to-end: wrote the Ruby tagging/backfill script (network iteration,
dictionary field detection, lead/conversion tagging logic), built the UI and
workflows with Product/Design, decided what got backfilled, ran it in production,
and did the post-launch analysis. Coordinated around a production deploy freeze
caused by an unrelated Sev1 before running the backfill. Results: tags grew from
407 to 956 (184→488 conversions, 223→468 leads = +135% customer-data
contextualization), ~1,300 signals pre-tagged across 380 customer networks at GA.
CSMs and BI teams consumed the output in Tableau/Gainsight dashboards.

## Story: Kafka Event Pipeline (Invoca)

Consumer Profile Service ingestion pipeline: single-service Kafka scale, ~35k
events/15min peaks (~39/sec), ~1.5–2.3M events/day, ~10–12M/week. p50 process time
~98ms, no consumer lag creep, empty DLQ. Feature-flagged rollout across producing
orgs. Events power identity graph and next-best-action features. Instrumented
Prometheus sidecars and custom Kafka metrics (throughput, consumer lag, DLQ, p50).

## Story: Data Lineage / Field Referencing (Invoca)

Built customer-data field-referencing across legacy Rails services: 7.8M field
references across 76.7k fields, ~102 references per field, 16 distinct referencer
types (integration points). 96% concentrated in two referencer types. Purpose:
know what breaks before field/schema changes; sized migrations against the 7.8M
reference table.

## Story: Incident Response (Invoca)

3 Sev1 incidents resolved, ~10 escalations, many alerts/bugs. Example: restored EU
reporting dashboards during an outage. Full incident lifecycle in Jeli: detection,
mitigation, blameless postmortem, action items, reports.

## Story: YouTube Integration Outage (Google)

High-priority incident on a YouTube integration, resolved during overnight on-call
with cross-team coordination under time pressure.

## Story: Google Ads Asset Library

Shipped Video Upload, Thumbnail, and Account Linking features. Asset Library was a
new product sharing components and architecture with Ads Creative Studio (globally
launched July 2022). Designed the front-end upload flow for faster, more reliable
uploads. Backend work in Java. Also led a security remediation project for Studio
(Google's rich-media creative authoring tool) and ran WCAG accessibility audits.

## Story: Goldman Sachs → Engineering

Four years running global Performance Review, Promotions, and compensation
benchmarking processes for the Compliance Division. Career-changed through
Fullstack Academy. Relevant domain empathy for HR-tech / people-tech roles and
finance/fintech adjacency.

## Fit-analysis heuristics learned from real screening

- LinkedIn "top applicant" badges reflect keyword overlap, not level or role
  identity — verify years-of-experience floors and what the role is fundamentally
  about before trusting them.
- Hard walls: 5+ year minimums, hard CS-degree requirements, "must have shipped
  LLM products", open-source-community-centric roles, design-portfolio roles,
  PM-track roles.
- Scarce strengths to lead with: Kafka/event streaming + observability, ad-tech
  domain (Google Ads + Invoca), quantified internal AI tooling, accessibility,
  finance adjacency (Goldman).
