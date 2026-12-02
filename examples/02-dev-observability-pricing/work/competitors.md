# Competitor Pricing, Packaging & Capability Audit (`competitor-pricing`)

- **Run ID:** `02-dev-observability-pricing`
- **Accessed Date:** `2026-12-02`
- **Target Segment:** Mid-market engineering teams (20–500 engineers)
- **Vendors Covered:** Datadog, Grafana Cloud, Honeycomb, Sentry, Better Stack, SigNoz

---

## Executive Comparison Matrix (List Pricing & Structural Traps)

| Vendor | Entry / Free Tier | Core Self-Serve / Mid-Market Tiers | Primary Billing Units | Major Pricing Traps for 20–500 Eng Teams | Enterprise / Governance Gate |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Datadog** | Up to 5 Basic hosts (1-day retention) | Infra Pro $15/host/mo; Infra Ent $23/host/mo; APM $31–$40/host/mo; Logs $0.10/GB + $1.70/M events (annual) | Per host + container-hr + custom metric series + GB ingest + M indexed events + per seat (On-Call/Apps) + AI Credits | Mandatory Infra attach for APM ($15+$31=$46/host/mo min); opaque custom metric overages; 50% on-demand log surcharge; Flex Compute "Contact Us"; high-water mark host/container metering | Multiple SAML Providers & Governance Console gated to Infra Enterprise ($23/host/mo); Basic Infra gated to Contact Sales |
| **Grafana Cloud** | $0 (10k series, 50 GB logs/traces/profiles, 3 users, 14-day retention) | Pro $19/mo platform fee + usage: $6.50/1k active series; $0.05/GB process + $0.40/GB write + $0.10/GB retain; K8s $7.20/host; App Obs $18/host; IRM $20/user | Active series / DPM (95th pct) + GB processed/written/retained + host-hrs + active users + AI tokens | `max(active_series, total_dpm/1)` multiplies bills 4x on Prometheus 15s default scrapes; double-billing host-hrs + telemetry on K8s/App/DB Obs; IRM bills anyone listed in a schedule | Enterprise $25,000/yr min commit gates BYOC, custom retention, and volume rates ($3/1k series) |
| **Honeycomb** | $0 (20M events/mo, 100M metrics data points/mo, 2 triggers) | Pro starts at $150/mo (50M–750M events/mo; $3.00/M events) + unlimited seats; Telemetry Pipeline $0.10/GB | Monthly events (1 span = 1 event) + time-series data points | **2.3x Pro hike** ($1.30/M → $3.00/M events; legacy grace period ends Dec 31, 2026); 150-span trace = 150 events; 90% throttling after 2 consecutive overage months; 750M/mo Pro ceiling | Service Map, Query Data API, SLO Reporting API, Refinery support & PrivateLink gated to Enterprise (10B+ events/yr) |
| **Sentry** | Developer $0 (1 user, 5k errors, 5GB logs/metrics, 5M spans, 50 replays) | Team $26/mo (annual, unlimited users); Business $80/mo (annual) + category Reserved or PAYG | 11 independent telemetry meters + Seer Wallet credits (Dec 8, 2026) | **Business tier 2x–3x unit rate penalty** on errors ($0.0011125 vs $0.0003625) and spans ($0.0000040 vs $0.0000020) just to unlock SAML2/SCIM; hard data drop when PAYG exhausted | SAML2 & SCIM gated to Business ($80/mo + higher unit rates); >100 Size Analysis builds gated to Enterprise |
| **Better Stack** | $0 (10 monitors, 1 status page, 100k exceptions, 3GB logs/traces, 30GB metrics) | Incident Mgmt $29/responder/mo annual ($34 monthly); Observability bundles $25–$420/mo (US) or $38–$630 (EU) or $88–$1,470 (SG) | Per responder + GB ingested/retained (logs/traces/metrics) + per-exception/replay + regional multipliers | **Up to 3.5x regional spread** (US vs SG); a-la-carte governance ($5/user Okta/Azure SSO, $208/mo audit logs, $208/mo status page SSO/white-label); opaque in-app AI SRE LLM pricing | Generic SAML SSO, SCIM, custom VPC & uptime SLAs gated to Enterprise; **No HIPAA compliance** |
| **SigNoz** | Community Edition $0 (self-hosted OSS on ClickHouse) | Cloud Teams $49/mo min (includes $49 usage); Logs/Traces $0.30/GB (15d) to $1.40/GB (1yr); Metrics $0.10/M samples (1mo) to $0.18/M (13mo) | GB ingested (by retention tier) + million metric samples; unlimited seats & hosts | **81x floor jump** ($49/mo Teams → $4,000/mo Enterprise) for Audit Logs, BYOC, or per-source log retention; 4.67x price jump for 1-yr vs 15-day log/trace retention; 15s scrapes multiply metric samples | Audit Logs, custom per-source retention, BYOC & Enterprise Self-Hosted gated to Enterprise ($4,000/mo+); OSS lacks SAML/RBAC |

---

## 1. Datadog

### Packaging & List Pricing
- **Free Tier:** Up to 5 Basic hosts with 1-day metric retention (`datadoghq.com/pricing/`).
- **Infrastructure Monitoring:**
  - *Basic:* "Contact sales for pricing" — core system metrics, 15-month metric retention once contracted, **0 custom metrics**, **0 custom events**, **container monitoring not supported** (can be mixed with Pro/Enterprise hosts).
  - *Pro:* **$15/host/month** billed annually (**$18** on-demand) — 100 custom metrics/host, 500 custom events/host, 5 containers/host allotted.
  - *Enterprise:* **$23/host/month** billed annually (**$27** on-demand) — 200 custom metrics/host, 1,000 custom events/host, 10 containers/host allotted, ML-based alerts, Live Processes, Governance Console, Multiple SAML Providers.
  - *DevSecOps Pro / Enterprise:* **$22/host/mo** annual (**$27** on-demand) / **$34/host/mo** annual (**$41** on-demand).
  - *Container overages:* **$0.002/container/hour** on-demand or **$1/container/month** prepaid (**$1.50** for DevSecOps Containers).
- **APM & Tracing:**
  - *APM:* **$31/host/month** annual (**$36** on-demand), **requires Infrastructure Monitoring attached** ($46/host/mo combined minimum with Infra Pro). Includes 1M indexed spans/APM host/month (or 1,370/host/hr).
  - *APM Pro (with Data Streams Monitoring):* **$35/host/mo** annual (**$42** on-demand).
  - *APM Enterprise (with Continuous Profiler):* **$40/host/mo** annual (**$48** on-demand); standalone Continuous Profiler starts at **$19/host/mo**.
  - *OTLP APM Ingest:* **$0.50/GB** of ingested spans/month.
  - *Serverless APM:* **$6/active application instance/mo** (Fargate, Cloud Run, App Service, etc.); **$10/M** traced invocations or state transitions.
- **Log Management:**
  - *Ingest:* **$0.10/GB** uncompressed ingested (or compressed GB scanned for Rehydration).
  - *Standard Indexing (15-day retention):* **$1.70/M log events/mo** annual (**$2.55** on-demand); 3/7/30/>30-day retention requires "Contact Us for Pricing."
  - *Flex Logs Starter (<2B/mo):* **$0.60/M events stored/mo** annual (**$0.90** on-demand, min 3-month retention).
  - *Flex Storage + Flex Compute:* Storage **$0.05/M events/mo** annual (**$0.075** on-demand); Flex Compute (XS/S/M/L per instance-hour) is **"Contact Us for Pricing"**. Does **not** support Log Monitors or Watchdog Insights.
  - *Log Forwarding to Custom Destinations:* **$0.25/GB** outbound per destination.
- **Add-On SKUs:** On-Call Standalone **$20/seat/mo** annual; Incident Management Standalone **$30/seat/mo** annual; Incident Response Bundle **$40/seat/mo** annual (**$58** on-demand); Datadog Apps **$20/MAU/mo** annual (**$24** monthly, **$29** on-demand); App Builder **$35/published app/mo** annual (**$51** on-demand); RUM Measure **$0.15/1k sessions**; RUM Investigate **$3/1k sessions**; AI Credits **$500 per 500 credits/mo** annual (**$600** monthly, **$1.30/credit** on-demand).

### Pricing Traps & Billing Mechanics
1. **Mandatory Infra + APM Stacking:** Host-based APM requires Infrastructure Monitoring attached ($15 + $31 = **$46/host/mo** baseline; **$63/host/mo** for Infra Ent + APM Ent).
2. **Opaque Custom Metrics Overages:** Overages beyond the 100/200-per-host allotment have no public list price on `datadoghq.com/pricing/` ("Contact us or reach out to your Sales or Customer Success rep for more details"), creating high-cardinality surprises (especially since log-based metrics count against this pool).
3. **50% On-Demand / Overage Penalty:** Log Standard Indexing jumps from $1.70 to $2.55/M (+50%), Flex Starter from $0.60 to $0.90 (+50%), and log commitment overages carry a **+50% surcharge** over annual rates.
4. **Dual-Metered Logs + Gated Flex Compute:** Teams pay both per-GB ingestion ($0.10/GB) and per-million indexed events ($1.70+/M), while Flex Logs separates storage ($0.05/M) from unpriced Flex Compute and drops Log Monitors/Watchdog.
5. **Non-Rollover AI Credits:** Monthly AI Credit bundles ($500/500 credits) reset monthly with no rollover; Bits Investigation consumes ~2.5 credits and Bits Code ~5 credits per run, overflowing automatically at **$1.30/credit**.

### Mid-Market Positioning, Startup Program & Recent Launches (Oct–Dec 2026)
- **Positioning:** Full-stack, enterprise-grade unified observability + security + developer portal + AI platform consolidating 20+ SKUs under one login. Best suited for 100–500+ engineer teams prioritizing turnkey integrations (1,000+) over unit cost predictability.
- **Startup Program:** *Datadog for Startups* (`datadoghq.com/partner/datadog-for-startups/`) offers **up to $100,000 in credits for 1 year** across the full platform for Series A or earlier startups that are new to Datadog and referred by an official partner.
- **Recent Launches (Oct–Dec 2026):**
  - Named a **Leader in the 2026 Gartner Magic Quadrant for Observability Pipelines** (published `2026-11-17`) and **Challenger in 2026 Gartner Magic Quadrant for SIEM**.
  - **Datadog Apps** ($20/MAU) allowing teams to embed React/TypeScript internal tools built via Claude Code, Cursor, Codex CLI, or Bits Code directly inside Datadog.
  - **Datadog AI Gateway** for governing LLM traffic/spend, native **OTel database mapping** (PostgreSQL, Redis, MongoDB), and **vertical Kubernetes rightsizing** for HPA workloads.

### Concrete Technical & Product Capability Gaps
- **Opaque Enterprise/Overage Pricing:** Basic hosts, >15-day log indexing, custom metric overage rates, and Flex Compute instance-hour prices are all "Contact Us" sales-gated.
- **Cross-Account Log Forwarding Unsupported:** Datadog explicitly notes forwarding logs from one Datadog account to another is "currently not supported."
- **Flex Logs Feature Stripping:** Flex Logs cannot power Log Monitors or Watchdog Insights, forcing active alerting logs onto expensive Standard Indexing.

---

## 2. Grafana Cloud

### Packaging & List Pricing
- **Free Tier ($0 Forever):** No credit card required; 10k active metric series, 50 GB logs, 50 GB traces, 50 GB profiles, 3 active visualization users, 3 active IRM users, 3 active AI users, 2,232 K8s host-hrs + 37,944 container-hrs, 2,232 App Obs & DB Obs host-hrs, 50k Frontend sessions, 100k API & 10k browser synthetics, 500 k6 VUh, 14-day retention across signals (`grafana.com/pricing/`).
- **Pro Tier (Self-Serve):** **$19/month platform fee** (includes Free allowances + 13-month metrics retention, 30-day logs/traces/profiles retention, 8x5 email support) + automatic tiered pay-as-you-go above free allowances:
  - *Metrics:* **$6.50 / 1,000 active series** (1 DPM resolution included; no retention charge).
  - *Logs, Traces & Profiles:* **$0.05/GB Process + $0.40/GB Write + $0.10/GB Retain** (beyond 30-day minimum).
  - *Kubernetes Monitoring:* **$0.01/host-hour ($7.20/host)** + **$0.0007/container-hour ($0.50/container)** *(plus telemetry generated)*.
  - *Application Observability:* **$0.025/host-hour ($18/host)** *(plus telemetry)*.
  - *Database Observability:* **$0.07/host-hour (~$51/host)** *(telemetry billed separately)*.
  - *Frontend Observability (RUM):* **$0.75 / 1,000 sessions**.
  - *Visualization Seats:* **$8/active user** (standard) or **$55/user** with Enterprise Plugins.
  - *Incident Response & Management (IRM):* **$20/active IRM user**.
  - *Grafana Assistant / Investigations / Agent Obs:* **$20/active AI user** (includes 40M tokens/user; **$2/1M additional tokens**); Investigations **$2/1M tokens** beyond 25M system pool; Agent Obs **$1.50/1k generations + $2/1M tokens**.
  - *Synthetics & k6:* **$5/10k API tests**, **$50/10k browser tests**, **$0.15/k6 VUh**.
- **Enterprise Tier:** Starts at **$25,000/year annual spend commit** — metrics as low as **$3/1k series**, custom retention, premium support, Federal Cloud, and Bring Your Own Cloud (BYOC).

### Pricing Traps & Billing Mechanics
1. **DPM Multiplier on Prometheus Defaults:** Pro includes only **1 DPM** (60-second scrape interval). Prometheus's default **15-second scrape interval generates 4 DPM**, and Grafana bills `billable_series = max(active_series, total_dpm / included_dpm)` at the 95th percentile — silently **4x-ing** a naive Prometheus setup's metrics bill (`grafana.com/docs/.../metrics/`).
2. **Host-Hour + Telemetry Double-Dipping:** Kubernetes Monitoring ($7.20/host + $0.50/container), Application Observability ($18/host), and Database Observability (~$51/host) all charge per-host-hour fees **in addition to** the underlying metrics, logs, and traces ingested.
3. **Process-Before-Drop Billing:** Adaptive Logs and Adaptive Traces lower *GBs written* ($0.40/GB) but **not** *GBs processed* ($0.05/GB), so noisy telemetry still incurs processing charges unless filtered before leaving customer infrastructure (`grafana.com/docs/.../logs/`).
4. **95th Percentile Monthly Lock-In & Query Fair Use:** Spikes exceeding ~36 hours in a 720-hour month lift the entire month's 95th percentile billable series. Query fair-use overages also apply above 20B MQU per 1k billable series and 100x written GB for logs.
5. **IRM Passive-User Billing Trap:** Merely being listed in an OnCall schedule or escalation chain makes a user an "active IRM user" ($20/mo) for the entire month even if they never receive or respond to a page (`grafana.com/docs/.../irm/`).

### Mid-Market Positioning, Startup Program & Recent Launches (Oct–Dec 2026)
- **Positioning:** Composable, open-standards-first (PromQL/LogQL/TraceQL/OTel) observability suite appealing to mid-market DevOps/SRE teams migrating off Datadog or scaling self-hosted LGTM stacks.
- **Startup Program:** Up to **$100,000 in Grafana Cloud credits for 12 months** (<$10M raised, <25 employees; includes Enterprise plugins, 24x7 support, 20% post-credit discount; requires reference customer agreement).
- **Recent Launches (Oct–Dec 2026):**
  - `2026-11-19`: Auto fit dashboard panels to content (public preview, Cloud + Grafana v13.4.0).
  - `2026-11-18`: Synthetic Monitoring Check Suggestions (experimental, Cloud-only).
  - `2026-11-17`: Service Center service discovery from Knowledge Graph entity graph (GA, Cloud-only) + Terraform IRM resources (`grafana_incident_role`, etc.).
  - `2026-11-16`: IRM team hours routing (GA) + horizontal scaling for Synthetic private probes (public preview, Cloud-only).
  - ObservabilityCON 2026: Expanded AI Assistant / Agent Observability and faster log search.

### Concrete Technical & Product Capability Gaps
- **Cloud-Only Feature Divergence:** Key late-2026 launches (Knowledge Graph Service Center, Synthetic Check Suggestions, horizontal private probes) explicitly have **"No self-managed release"**, widening the gap with Grafana OSS/Enterprise self-hosted.
- **High-Commitment Gate for BYOC:** Bring Your Own Cloud deployment and custom retention require at least a **$25,000/year** Enterprise contract.
- **Seat + Plugin + IRM Stacking:** Standard Visualization ($8/user), Enterprise Plugins ($55/user), IRM ($20/user), and AI Assistant ($20/user) create multi-seat complexity for 100+ engineer orgs.

---

## 3. Honeycomb

### Packaging & List Pricing
- **Free Tier ($0 Forever):** Up to **20M events/month** and **100M metrics data points/month**, 2 Triggers, Distributed Tracing, BubbleUp, OpenTelemetry support, Canvas, Personal Agent, Honeycomb MCP, Anomaly Detection (5 signals), Agent Timeline, AI Ecosystem (`honeycomb.io/pricing`).
- **Pro Tier (2026 Generation, effective July 1, 2026; legacy grace period ends Dec 31, 2026):**
  - Starts at **$150/month** for **50M events/month** and **250M time-series data points/month**, scaling across four tiers up to **750M events/month** and **3.75B data points/month**.
  - New effective per-event rate is **$3.00 per million events** (up 2.3x from **$1.30/M** on legacy plans; `docs.honeycomb.io/get-started/honeycomb/2026-pro-plan-changes`).
  - Includes **unlimited seats**, **unlimited querying**, 100 Triggers, 2 SLOs, SAML/Google SSO, Goal Agents, Canvas, and Honeycomb MCP.
- **Enterprise Tier:** Custom pricing starting with a **10 billion events/year** base allowance (~833M/mo), 300+ Triggers, 100+ SLOs, **Service Map**, **Query Data API**, **SLO Reporting API**, **AWS PrivateLink**, **Enterprise Support for Refinery**, and Honeycomb Private Cloud.
- **Telemetry Pipeline:** Starting at **$0.10/GB** (OpenTelemetry processing and fleet management).

### Pricing Traps & Billing Mechanics
1. **2026 Pro Plan 2.3x Rate Hike & Dec 31, 2026 Cliff:** Honeycomb raised Pro per-event pricing from $1.30/M to **$3.00/M events** (bundling Time Series Metrics & AI features). Legacy teams hit a hard **December 31, 2026** grace-period deadline, after which Honeycomb auto-migrates teams based on *plan tier rather than actual consumption* (forcing a 20% legacy annual-lock workaround or an immediate jump).
2. **Span-Count Explosion:** Every OpenTelemetry span counts as one billable event (`150-span trace = 150 events`; `how-honeycomb-calculates-usage`). Deeply instrumented microservices or chatty AI agent workflows rapidly exhaust the 50M–750M Pro tiers unless teams deploy and maintain Honeycomb Refinery tail-sampling.
3. **Aggressive 90% Throttling on Consecutive Overages:** Exceeding EPM or DPPM limits for a **second consecutive month** puts Free/Pro teams into Danger (Red) with a 10-day countdown, after which Honeycomb randomly accepts **1 in 10 events and rejects 90%** until ingestion stays under daily target for **72 hours** (Enterprise is exempt from throttling).
4. **Hard Pro Ceiling (750M/mo) & 60-Day Retention:** The 2026 Pro tier caps at 750M events/mo (down from legacy Pro1500), pushing mid-market teams above 750M/mo into custom Enterprise contracts (10B/yr minimum). Events and logs have a **fixed 60-day retention**.
5. **Enterprise Feature Gates:** Service Map, Query Data API, SLO Reporting API, PrivateLink, and Refinery support are all locked behind custom Enterprise contracts.

### Mid-Market Positioning, Startup Program & Recent Launches (Oct–Dec 2026)
- **Positioning:** High-cardinality distributed tracing and wide-event debugging specialist for cloud-native engineering teams (especially OTel adopters and AI-native teams) who value unlimited seats/querying and bubble-up root-cause analysis over all-in-one infra/on-call consolidation.
- **Startup Program:** *Honeycomb for Builders* (`honeycomb.io/honeycomb-for-builders`) — **Pro Bronze** (Pro500 free in perpetuity for OSS/non-profit/academic), **Pro Silver** (Pro750 at 50% off for 1 year for Pre-seed/Seed/Early Series A), **Pro Gold** (Pro750 free for 1 year for accelerator + OTel startups).
- **Recent Launches (Late 2026):**
  - **Goal Agents GA** (`changelog.honeycomb.io`): Proactive background AI SRE agents running on schedules or deploy webhooks to surface Findings in Canvas.
  - **Notebook View in Canvas** & **Canvas GitHub PRs**: Linear notebook investigation mode + opening GitHub PRs directly from Canvas investigations.
  - **AI Ecosystem GA**: Fleet-wide AI agent performance, failure/retry loop detection, and estimated LLM cost tracking.
  - **2026 UI Refresh** (`2026-09-24`): Dark-mode Query Builder and rare-event heatmap enhancements.

### Concrete Technical & Product Capability Gaps
- **No Native Incident Paging / On-Call / Status Pages:** Honeycomb handles Triggers and SLOs but lacks built-in phone/SMS on-call schedules and public status pages (requires PagerDuty/Slack/Better Stack).
- **No Built-In Session Replay or Synthetic Browser Monitoring:** Frontend Observability covers telemetry, but lacks full visual session replay and hosted Playwright/synthetic probes.
- **No Self-Hosted Open-Source Option:** Strictly SaaS or Enterprise Private Cloud (no OSS self-hostable backend like SigNoz or Grafana LGTM).

---

## 4. Sentry

### Packaging & List Pricing
- **Developer (Free):** **$0**, **1 user only**, 5k errors, 5GB logs, 5GB application metrics, 5M spans, 50 replays, 1 uptime monitor, 1 cron monitor, 1GB attachments, 100 size analysis builds, 30-day lookback, 10 custom dashboards (`sentry.io/pricing/`, `docs.sentry.io/pricing/`).
- **Team:** **$26/month** billed annually — **unlimited users**, 50k errors, 5GB logs, 5GB app metrics, 5M spans, 50 replays, 1 uptime monitor, 1 cron monitor, 1GB attachments, 20 custom dashboards, 90-day lookback.
- **Business:** **$80/month** billed annually — Team allowances + unlimited custom dashboards, 1,000 metric monitors (vs 20), advanced quota/spend management, **SAML2 + SCIM support**, additional sampled retention.
- **Enterprise:** Custom ("contact sales") — TAM, dedicated support, additional Size Analysis builds beyond 100.
- **Per-Category Overages (Reserved vs PAYG, `docs.sentry.io/pricing/`):**
  - *Errors:* Team Reserved **$0.000290–$0.000120** / PAYG **$0.0003625–$0.000150** per error; **Business** Reserved **$0.000890–$0.000240** / PAYG **$0.0011125–$0.000300** per error.
  - *Tracing (Spans):* Team Reserved **$0.0000016–$0.0000014** / PAYG **$0.0000020–$0.0000018** per span; **Business** Reserved **$0.0000032–$0.0000029** / PAYG **$0.0000040–$0.0000036** per span.
  - *Logs & App Metrics:* **$0.50/GB** (PAYG only).
  - *Session Replays:* **$0.00300–$0.001962** Reserved / **$0.00375–$0.002453** PAYG.
  - *Continuous Profiling / UI Profiling:* **$0.0315/hr** / **$0.25/hr** (PAYG only).
  - *Cron / Uptime Monitors:* **$0.78/monitor** / **$1.00/monitor** (PAYG only).
  - *Seer AI Debugger:* **$40/active contributor/mo** until **Dec 8, 2026** (2+ PRs/mo; all GitHub repo members / GitLab group members counted); **starting Dec 8, 2026**, transitions to **Seer Wallet usage-based credits** (Issue Scans **$0.0030–$0.002187/run**; Issue Fixes **$1.00/run**).

### Pricing Traps & Billing Mechanics
1. **Business Tier 2x–3x Unit Rate Multiplier (SAML/SCIM Tax):** Mid-market teams (50–500 engineers) needing **SAML2 SSO and SCIM provisioning** are forced onto the **Business plan** (`docs.sentry.io/organization/authentication/sso/`). Upgrading from Team ($26) to Business ($80) doesn't just add $54/mo — it **doubles to triples** the per-unit price on every error ($0.0011125 vs $0.0003625 PAYG for >50k–100k) and every span ($0.0000040 vs $0.0000020 PAYG for >5M–100M)! Mid-cycle upgrades also recalculate existing PAYG budgets at Business rates, accelerating exhaustion.
2. **Hard Data Drop Cliff:** Once reserved volume and PAYG budget are exhausted, Sentry **drops all subsequent incoming data** for the remainder of the billing cycle (`docs.sentry.io/pricing/`), creating blind spots during error storms unless teams maintain large uncapped PAYG buffers.
3. **11 Separate Metered Silos & PAYG-Only Categories:** Logs ($0.50/GB), Application Metrics ($0.50/GB), Continuous/UI Profiling, and Cron/Uptime monitors cannot be pre-purchased via discounted Reserved Volume—they draw strictly from PAYG. Unused reserved volume expires monthly.
4. **Seer Contributor Trap (Retiring Dec 8, 2026):** Prior to Dec 8, 2026, Seer's $40/active-contributor model billed across entire GitLab groups or GitHub repo committers; post-Dec 8, Issue Fixes cost **$1.00/run** via a separate Seer Wallet.

### Mid-Market Positioning, Startup Program & Recent Launches (Oct–Dec 2026)
- **Positioning:** Developer-first application debugging, error tracking, session replay, and lightweight APM/logs with unlimited user seats on paid tiers—positioned as a developer workflow companion rather than a full infrastructure/host observability replacement.
- **Startup Program:** `sentry.io/for/startups/` exists, but exact credit dollar amounts and eligibility criteria are rendered inside a client-side JavaScript widget (`Startup Terminal Loading`) and were not exposed in static HTML (**Unresolved Gap**).
- **Recent Launches (Nov–Dec 2026, `sentry.io/changelog/`):**
  - `2026-12-08` (announced): Seer AI Wallet & usage-based credits cutover.
  - `2026-11-30`: Apple SDK symbolicated flame graphs for MetricKit hangs.
  - `2026-11-23`: Python SDK 3.0 + **Custom Inbound Filters** (drop unwanted telemetry before quota).
  - `2026-11-20`: Amazon Bedrock LLM tracing in Python & JS SDKs.
  - `2026-11-18`: "See when and why Sentry dropped your data" visibility in Explore charts.
  - `2026-11-05`: **Connect Seer Agent to Grafana telemetry** (correlating Sentry errors with Grafana metrics/logs/traces).

### Concrete Technical & Product Capability Gaps
- **No Infrastructure / Host / Kubernetes / Database Monitoring:** Sentry focuses on application code, traces, replays, and app logs; teams still need Grafana, Datadog, or SigNoz for host, Kubernetes, network, and database performance (highlighted by Sentry's Nov 5, 2026 Grafana connector for Seer).
- **No Built-In On-Call Escalation / Phone & SMS Paging:** Relies on PagerDuty, Opsgenie, Slack, or incident.io.
- **90-Day Max Self-Serve Retention:** Long-term historical telemetry requires custom Enterprise contracts.

---

## 5. Better Stack

### Packaging & List Pricing
- **Free Tier ($0/mo):** 10 monitors & heartbeats (3-min checks), 1 status page, 100k exceptions/mo, 5k session replays, 3 GB logs (3-day retention), 3 GB traces (3-day retention), 30 GB metrics, 3 GB web events (3-day retention) (`betterstack.com/pricing`).
- **Incident Management & On-Call:** **$29/responder/month** billed annually (**$34** monthly) — includes unlimited phone call & SMS alerts, on-call scheduling, monitoring, and status pages. All Telemetry-only team members are **free**; only Responders with Incidents access are billed. Slack & Teams channel-per-incident workflows add **+$9/responder/mo**; Call routing **$208/phone number/mo** annual (**$250** monthly).
- **Observability Bundles (30-day logs retention; regional pricing):**
  - *US:* Nano **$25/mo** annual (**$30** monthly, 40GB each traces/logs/metrics), Micro **$100/mo** (**$120**, 160GB each), Mega **$210/mo** (**$250**, 340GB each), Tera **$420/mo** (**$500**, 700GB each).
  - *Europe:* Nano **$38/$45**, Micro **$150/$180**, Mega **$315/$375**, Tera **$630/$750**.
  - *Singapore:* Nano **$88/$105**, Micro **$350/$420**, Mega **$735/$875**, Tera **$1,470/$1,750**.
- **Pay-As-You-Go Unit Rates (US / EU / SG):**
  - *Logs & Traces:* **$0.15 / $0.10 / $0.35 per GB ingested** + **$0.08 / $0.05 / $0.18 per GB/mo retention**.
  - *Metrics (2026 GB-based model):* **$0.75 / $0.50 / $1.75 per GB/mo** retained uncompressed (`betterstack.com/docs/logs/billing-for-metrics/`).
  - *Error Tracking:* **$0.000075 / $0.000050 / $0.000175 per exception** (90-day retention).
  - *Session Replay:* **$0.00225 / $0.00150 / $0.00525 per replay** (90-day retention).
  - *Uptime / Status Pages:* +50 monitors **$21/mo** annual (**$25** monthly); Playwright checks **$1/100 min** (30s min run); additional status page **$12/mo** annual (**$15** monthly).
- **AI SRE:** Consumption-based LLM model pricing (Anthropic, OpenAI, DeepSeek, Gemini, etc.) listed as "per model prices in-app pricing."
- **Enterprise:** Custom quote — Generic SAML SSO, SCIM, custom VPC/cluster, custom data locations, support/uptime SLAs.

### Pricing Traps & Billing Mechanics
1. **Up to 3.5x Regional Pricing Spread:** Selecting Singapore over US or EU raises bundle and unit rates drastically (e.g., Tera bundle jumps from **$420/mo US** to **$630/mo EU** to **$1,470/mo SG**; Metrics jump from **$0.50/GB EU** to **$0.75/GB US** to **$1.75/GB SG**).
2. **A-La-Carte Security & Governance Tax:** Google SSO is free, but **Okta and Azure SSO cost $5/user/mo**; **Generic SAML SSO** and **SCIM** are gated to custom Enterprise; **Audit Logs** cost **$208/mo annual ($250 monthly)**; Status Page white-labeling, SSO, IP allowlisting, and custom email domain each cost **$208/mo annual ($250 monthly) per page**.
3. **Support & Migration Thresholds:** Dedicated Slack channel requires **>$1k/month spend**; 24/7 phone support is **$5,000/mo**; "Call the CEO" is **$10,000/mo**.
4. **One-Way 2026 Metrics Model Migration:** Pre-2026 accounts remain on legacy datapoints billing (`aggregations × active series × retention days`), while 2026+ accounts pay per uncompressed GB retained. Migrating from legacy datapoints to GB is a **permanent one-way change** (`billing-for-metrics/`).
5. **Opaque AI SRE Token Pricing:** Per-model AI SRE pricing is only visible inside the app rather than published on the public pricing page.

### Mid-Market Positioning, Startup Program & Recent Launches (Oct–Dec 2026)
- **Positioning:** All-in-one ClickHouse-powered "Datadog + PagerDuty + Sentry + Statuspage" consolidator targeting fast-moving startups and mid-market engineering teams (20–250 engineers) with aggressive TCO comparisons (`betterstack.com/enterprise` estimates $449/mo for 700GB each vs $3,277 Sentry, $5,250 Grafana Cloud, $38,640 Datadog—assuming EU region and 1 responder) and a contract-buyout offer for Datadog migrators.
- **Startup Program:** No dedicated public startup credit page was found (`betterstack.com/startups` returned HTTP 404; **Unresolved Gap**), though Better Stack offers a generous permanent free tier and a 60-day money-back guarantee.
- **Recent Launches (Oct–Dec 2026, `betterstack.com/tag/changelog`):**
  - `2026-11-20` (Changelog #20): **Better Stack plugin for Codex** with MCP Events support (150+ tools).
  - Nov 2026 (Changelog #19): **Better Stack plugin for Claude** (AI SRE inside Claude).
  - `2026-10-29` (Changelog #18): Rebuilt native iOS & Android mobile apps with real-time AI SRE chat streaming.
  - `2026-10-15` (Changelog #17): Proactive AI SRE wake-up before human paging.
  - `2026-10-01` (Changelog #16): AI SRE automated GitHub PR error fixes.

### Concrete Technical & Product Capability Gaps
- **No HIPAA Compliance:** Better Stack explicitly states on `betterstack.com/pricing` that it is **"currently not HIPAA compliant,"** disqualifying healthcare/healthtech mid-market buyers.
- **Missing Continuous Code Profiling & Deep Database Query Monitoring:** Lacks eBPF/runtime CPU & memory flamegraph profiling (vs Datadog/Grafana Pyroscope/Sentry) and dedicated query-plan DBM.
- **Opaque AI SRE Costs:** No public rate card for LLM consumption in AI SRE.

---

## 6. SigNoz

### Packaging & List Pricing
- **Community Edition (Self-Hosted OSS):** **$0**, Apache/OSS self-hosted on ClickHouse (`signoz.io/pricing/`). Includes core APM, logs, metrics, exceptions, LLM monitoring (OpenLLMetry), CI/CD DORA metrics, and Google Workspace SSO—but **excludes SAML/OIDC SSO, fine-grained RBAC, Anomaly Detection, SOC2/HIPAA, one-click AWS integrations, and Audit Logs**.
- **SigNoz Cloud (Teams):** Starts at **$49/month minimum** (reduced from $199/mo in May 2025; includes $49 of usage, e.g., ~163 GB of logs/traces or 490M metric samples), **unlimited teammates**, **unlimited hosts**, **no special pricing for custom metrics**, and **no separate indexing, querying, or rehydration fees**. Includes SAML/OIDC SSO, fine-grained RBAC, MCP Server & Noz AI teammate, and SOC2 Type II / HIPAA (BAA is an add-on).
  - *Logs & Traces (by retention):* 15d **$0.30/GB**, 30d **$0.40/GB**, 90d **$0.60/GB**, 180d **$0.80/GB**, 1yr **$1.40/GB**.
  - *Metrics (by retention):* 1mo **$0.10/M samples**, 3mo **$0.12/M**, 6mo **$0.15/M**, 13mo **$0.18/M**.
- **Enterprise:** Custom pricing **starts at $4,000/month** — choice of **SigNoz Cloud Dedicated** (includes usage up to $4,000), **BYOC** (managed by SigNoz in customer's cloud account), or **Enterprise Self-Hosted** (support + on-prem security tightening). Unlocks **Audit Logs**, **per-source custom log retention**, included **BAA**, dedicated Slack, and SLA with downtime developer pairing.

### Pricing Traps & Billing Mechanics
1. **81x Tier Cliff ($49/mo → $4,000/mo) for Audit Logs, BYOC & Self-Hosted SSO/RBAC:** Mid-market teams needing **Audit Logs** or **per-source log retention** (e.g., keeping security logs 1 year while keeping debug logs 15 days) or **BYOC** cannot buy them as small add-ons on Teams—they must jump from $49/mo to a **$4,000/mo minimum Enterprise commitment** (`signoz.io/pricing/`). Similarly, self-hosted teams wanting SAML or RBAC cannot get them in Community Edition.
2. **4.67x Retention Multiplier on Logs & Traces:** Because SigNoz bundles ingestion + storage into a single per-GB rate tied to retention, moving from 15-day ($0.30/GB) to 30-day ($0.40/GB) adds +33%, and 1-year retention ($1.40/GB) costs **4.67x** per GB ingested—with **no per-source retention** on the Teams plan!
3. **Sample-Frequency Multiplier on Metrics:** Billing at $0.10/M samples means 10,000 time series scraped every 30s = 864M samples/mo ($86.40/mo), whereas 15s scrapes double that to $172.80/mo (`signoz.io/pricing/`).
4. **OSS Operational Upgrade Costs:** Late-2026 self-hosted upgrades (`v0.149.0`–`v0.152.0`) require planning extra collector CPU/memory, ClickHouse CPU, and disk for `body_v2` dual-ingestion, plus migrating from ZooKeeper to ClickHouse Keeper and Altinity Helm chart 1.0.0 (`signoz.io/changelog/`).

### Mid-Market Positioning, Startup Program & Recent Launches (Oct–Dec 2026)
- **Positioning:** OpenTelemetry-native, ClickHouse-backed "no host tax / no seat tax / no custom metrics penalty" Datadog alternative for cost-conscious mid-market teams (including Datadog dashboard migration support for Teams spending >$999/mo).
- **Startup Program:** *SigNoz Cloud for Startups* (`signoz.io/startups/`) — **$19/month** (vs $49/mo) for the first **12 months**, including $19 of telemetry usage (<3 years old, <30 employees, <$6M raised).
- **Recent Launches (Oct–Dec 2026, `signoz.io/changelog/`):**
  - `2026-11-26` (`v0.152.0`): Floating/tabbed **Noz AI** panel, **AI/LLM trace-based alerts**, Helm chart 1.0.0 & ClickHouse Keeper migration, v1 saved view API removal.
  - `2026-11-18` (`v0.151.0`): Top List & Geo Map dashboard panels, custom role user-management delegation.
  - `2026-11-16` (`v0.150.0`): Server-side v3 alert rules API, Traces Explorer span drawer, self-hosted Jira alert channel, AI Observability saved views.
  - `2026-11-04` (`v0.149.0`): Native JSON log body storage (`body_v2`) + role scoping by `service.name` and `deployment.environment.name`.
  - `2026-10-28` (`v0.148.0`): **AI Trace Thread View** (OpenAI, Anthropic, Gemini, LangChain, OpenInference, OpenLLMetry) + one-click GCP Collector setup.

### Concrete Technical & Product Capability Gaps
- **No Built-In On-Call / Paging / Status Pages:** Relies on external notification channels (PagerDuty, Opsgenie, incident.io, JSM Ops, Slack, MS Teams, Telegram).
- **No Session Replay, Synthetic Browser Testing, or Continuous Profiling:** Offers Web Vitals / mobile monitoring and trace-based Exceptions Monitoring, but lacks visual session replay, Playwright/synthetic probes, and runtime CPU/memory continuous profiling.
- **No Per-Source Log Retention on Teams:** Forces a single retention multiplier across all logs unless upgrading to $4,000/mo Enterprise.

---

## Unresolved Gaps & Verification Notes

| Vendor | Unresolved Gap | Queries / Checks Attempted |
| :--- | :--- | :--- |
| **Datadog** | Exact list prices for Infrastructure Basic hosts, Custom Metrics overages beyond 100/200 per host, >15-day Standard Log Indexing, and Flex Compute (XS/S/M/L) instance-hours are all gated behind **"Contact Us / Contact sales"** on `https://www.datadoghq.com/pricing/`. | Direct fetch & HTML parse of `https://www.datadoghq.com/pricing/` and `https://docs.datadoghq.com/account_management/billing/custom_metrics/`; web search `Datadog pricing APM infrastructure logs custom metrics billing unit host GB`. |
| **Grafana Cloud** | Exact Enterprise volume discount schedules (beyond the "$25,000 / year spend commit" and "As low as $3 / 1k series" anchor) are custom-quoted via sales. | Direct fetch of `https://grafana.com/pricing/` and `https://grafana.com/docs/grafana-cloud/platform/pricing-and-usage/metrics/`. |
| **Honeycomb** | Exact Enterprise event/DPPM volume tier pricing (beyond the "10 billion events per year" starting allowance) and AI Goal Agent hour overage rates are custom-quoted via sales. | Direct fetch of `https://www.honeycomb.io/pricing`, `https://docs.honeycomb.io/get-started/honeycomb/2026-pro-plan-changes`, and `https://docs.honeycomb.io/get-started/manage-costs/how-honeycomb-calculates-usage`. |
| **Sentry** | Exact startup credit dollar amount & eligibility rules on `https://sentry.io/for/startups/` are rendered inside a client-side JavaScript widget (`Startup Terminal Loading`) and absent from static HTML; Enterprise tier pricing and >100 Size Analysis build pricing are sales-gated (`sales@sentry.io`). | Direct fetch of `https://sentry.io/for/startups/`, `https://sentry.io/pricing/`, and `https://docs.sentry.io/pricing/`. |
| **Better Stack** | Public startup credit program terms (`https://betterstack.com/startups` returned HTTP 404); AI SRE per-model LLM token/run prices (marked "in-app pricing" on `https://betterstack.com/pricing`); Enterprise custom SAML/SCIM/VPC quotes. | Direct fetch of `https://betterstack.com/pricing`, `https://betterstack.com/enterprise`, `https://betterstack.com/startups` (404); web search `site:betterstack.com pricing logs traces uptime responders overage startups changelog 2026`. |
| **SigNoz** | Enterprise pricing above the "$4,000/month" floor (Dedicated / BYOC / Enterprise Self-Hosted) and Teams BAA add-on price are sales-gated ("Talk to sales"). | Direct fetch of `https://signoz.io/pricing/` and `https://signoz.io/startups/`. |
