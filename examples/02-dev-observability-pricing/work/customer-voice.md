# Voice of Customer Notes (Generated from claims_customer.json)

## 1. A practitioner team migrating from Datadog to self-hosted SigNoz for Canadian data residency reported big cost savings and a more targeted UI, while noting that SigNoz's web UI is not responsive on mobile. (2026-11-18)
- **Source:** Show HN: PocketOps for SigNoz: The Open Source Datadog Alternative (https://news.ycombinator.com/item?id=50551614)
- **Excerpt:** "We recently moved our observability stack from DataDog to a self-hosted SigNoz instance to retain Canadian data residency. It's been incredible thus far, big cost savings and a more targeted UI. One downside was that the web UI for SigNoz isn't responsive at all."

## 2. Practitioners report that once Datadog spend crosses an executive cost threshold, switching barriers collapse quickly—with one organization ditching Datadog in under a month. (2026-11-12)
- **Source:** HN Comment on Anthropic IPO (Vendor Switching Thresholds) (https://news.ycombinator.com/item?id=50469553)
- **Excerpt:** "Once the cost reaches a threshold, everything is doable. We ditched Datadog in less than a month."

## 3. Engineers report cases where mid-market companies pay more for Datadog than for the underlying cloud hosting resources being monitored, prompting active migration plans. (2026-10-29)
- **Source:** HN Comment on GitLab Security Incident (Datadog Spend vs. Hosting) (https://news.ycombinator.com/item?id=50286888)
- **Excerpt:** "My new company find themselves paying more for DD than hosting resources they monitor. That’s ending soon!"

## 4. Practitioners warn that LLM-assisted instrumentation and automated log/metric generation will inflate Datadog bills further. (2026-10-29)
- **Source:** HN Comment on GitLab Security Incident (LLM Telemetry Growth) (https://news.ycombinator.com/item?id=50283925)
- **Excerpt:** "Also probably more logs and more metrics since LLMs can scale instrumentation, signals and auditing far beyond what humans could ever process, which in turn, more tokens. Probably larger Datadog bills too."

## 5. Engineers report heavy browser memory consumption in Datadog's web UI, citing roughly 1 GB RAM per Firefox tab. (2026-10-22)
- **Source:** HN Comment on WorldTUI (Datadog Web UI Resource Usage) (https://news.ycombinator.com/item?id=50192023)
- **Excerpt:** "If I had to complain about any site/app it'd be datadog... each tab uses like 1gb in firefox."

## 6. Users experienced a Datadog APM UI outage where the status page initially showed operational before updating to acknowledge disrupted metrics queries. (2026-10-28)
- **Source:** Is Datadog Down (HN Thread) (https://news.ycombinator.com/item?id=50276013)
- **Excerpt:** "We are unable to access Datadog. Their status website says everything is operational. But the APM site is not loading and is just stuck."

## 7. SRE practitioners report cutting Datadog bills through aggressive sampling, retention reductions, and disabling features like container monitoring, noting high prices discourage developer adoption. (2026-10-06)
- **Source:** Ask HN: Is observability broken for you? (https://news.ycombinator.com/item?id=49977695)
- **Excerpt:** "When I was an SRE, around 2022 we got asked to dramatically lower our DataDog costs, which mostly meant a lot of sampling and fighting over retention. We also had to turn off some features we liked like container monitoring."

## 8. Counter-signal: Teams with lean engineering headcount accept Datadog's higher cost because they lack dedicated staff to operate self-hosted observability infrastructure. (2026-01-11)
- **Source:** HN Comment: Datadog vs. Self-Hosted Headcount Tradeoff (https://news.ycombinator.com/item?id=46572610)
- **Excerpt:** "OTOH we used Datadog for telemetry, which was expensive but made sense since we didn't have enough headcount with the skills to support something self-hosted."

## 9. Counter-signal: Engineering teams attempting to replace Datadog by stitching together OpenTelemetry collectors and self-hosted backends report getting crushed by integration complexity. (2026-08-22)
- **Source:** HN Comment on OTel isn't going well (Datadog Replacement Complexity) (https://news.ycombinator.com/item?id=49401661)
- **Excerpt:** "Our team tried to set up open telemetry to replace Datadog and got totally crushed in complexity. The model of having Open Telemetry just be for standardizing & exporting to other backends, needing glue for each part of the setup was nuts."

## 10. Paid Sentry Team users report constant '200% over' limit alert noise because Sentry lacks per-product pay-as-you-go (PAYG) thresholds and forces oversized reserved bundles (e.g., 5k replays minimum or no single-monitor add-on). (2026-11-22)
- **Source:** getsentry/sentry #132111: Add user-defined per-product PAYG thresholds (https://github.com/getsentry/sentry/issues/132111)
- **Excerpt:** "I could buy a reserved 5k replays, but that's double what I need - and there's no option to buy just one more monitor."

## 11. Sentry's automatic Spike Protection does not apply to logs, leaving PAYG log ingestion vulnerable to sudden surges that exhaust the monthly PAYG budget until the cap is hit and logs drop. (2026-11-18)
- **Source:** getsentry/sentry #131721: Apply Spike Protection to logs (https://github.com/getsentry/sentry/issues/131721)
- **Excerpt:** "Spike Protection applies only to errors, transactions/spans, and attachments ( docs ), so there is no automatic protection against log volume surges."

## 12. Practitioners report that self-hosting Sentry requires nearly 16 GB RAM by default, driving smaller teams who only want grouped exceptions to lightweight Sentry-SDK-compatible alternatives. (2026-09-29)
- **Source:** HN Comment: What Sentry's 16GB selfhosted taught me (https://news.ycombinator.com/item?id=49900335)
- **Excerpt:** "What I was trying to say is that if you only want grouped exceptions and a stack you can read, Sentry's default self-host is the wrong machine. Their docs ask for almost 16 GB RAM."

## 13. Counter-signal: Many startups skip broader APM/infrastructure tooling and rely primarily on Sentry because it covers baseline production error visibility with minimal setup. (2026-10-08)
- **Source:** HN Comment on Ask HN: Is observability broken for you? (https://news.ycombinator.com/item?id=50014009)
- **Excerpt:** "Honestly, we just bit the bullet and didn't do much other than use Sentry. In hindsight, we probably should've done more, but this seems like where most of the startup industry is at anyway."

## 14. Grafana users inspecting high-cardinality string columns encounter quadratic O(u x s) selection checks in the table value filter, degrading UI responsiveness at large option counts. (2026-12-01)
- **Source:** grafana/grafana #139355: Table: Avoid quadratic selection checks in high-cardinality value filters (https://github.com/grafana/grafana/issues/139355)
- **Excerpt:** "The table column value filter performs quadratic membership checks when many distinct options are selected. This affects high-cardinality string columns and any other column using the value-list filter; it is not specific to numeric fields or value mappings."

## 15. Grafana Alloy's Docker log collector deletes its read position when a container stops, causing Alloy to re-read and re-ship the entire retained container log history to Loki on restart and inflating log ingestion volume. (2026-09-04)
- **Source:** grafana/alloy #7036: loki.source.docker deletes read position on container stop (https://github.com/grafana/alloy/issues/7036)
- **Excerpt:** "Stopping a container deletes its read position, so the next time that container starts, Alloy re-reads its log from the beginning and re-sends the whole retained history to Loki."

## 16. Grafana Mimir store-gateways are susceptible to OOM crashes when expanding postings for high-cardinality labels across concurrent blocks. (2026-10-09)
- **Source:** grafana/mimir #16836: store-gateway OOM when processing matchers with high-cardinality labels (https://github.com/grafana/mimir/issues/16836)
- **Excerpt:** "The store-gateway is susceptible to OOM when it expands postings for high-cardinality labels."

## 17. Single-binary Grafana Loki ingesters fail to evict gRPC streams sent with non-canonical label order, silently exhausting the 5,000-stream limit and refusing new logs. (2026-10-28)
- **Source:** grafana/loki #25838: Ingester never frees streams pushed over gRPC with non-canonical label strings (https://github.com/grafana/loki/issues/25838)
- **Excerpt:** "Logs still arrive, but every stream such a client ever creates stays in memory and counts toward the stream limit until Loki restarts. Ours hit the 5000-stream limit and then refused all new streams."

## 18. Kubernetes operators using Grafana's k8s-monitoring Helm chart 4.6.1 with spanMetrics events enabled hit immediate Alloy >= 1.19 collector startup crash-loops. (2026-11-23)
- **Source:** grafana/k8s-monitoring-helm #3226: spanMetrics events.enabled crash-loops Alloy >= 1.19 (https://github.com/grafana/k8s-monitoring-helm/issues/3226)
- **Excerpt:** "Alloy v1.19.0 and later refuse that, so the collector exits at startup and the pod crash-loops. The chart has no value for event dimensions, so span-metric events can't be turned on at all."

## 19. Practitioners report that self-hosting Grafana's modular LGTM stack gets out of hand once teams try to correlate logs, metrics, and traces with OpenTelemetry, while SigNoz exhibits inconsistent PromQL panel support. (2026-08-22)
- **Source:** HN Comment on OTel isn't going well (Grafana LGTM vs. SigNoz) (https://news.ycombinator.com/item?id=49404850)
- **Excerpt:** "Grafana is fine to get to a selfhosted basic install. But once you try to actually connect logs, metrics, traces in selfhosted context and perhaps sprinkle some otel in...that sht gets out of hand very fast."

## 20. Counter-signal: Teams adopt Grafana Cloud (and Grafana's Bring Your Own Cloud option at larger scale) specifically to avoid operating Mimir, Loki, Tempo, Pyroscope, and k6 in-house. (2026-04-16)
- **Source:** HN Comment on Grafana Cloud and BYOC (https://news.ycombinator.com/item?id=47798541)
- **Excerpt:** "You use cloud if tou have super broad product usage, so you don’t have to run and maintain Grafana, Mimir, Loki, Tempo, Pyroscope, k6, etc. all yourself."

## 21. Practitioners note that Honeycomb's wide-events model optimizes developer velocity via Refinery tail-sampling, but argue teams running frequent SLO/alert queries save substantially using a hybrid OTel Collector plus Prometheus/Mimir stack. (2026-10-25)
- **Source:** HN Comment on Wide Events vs. Metrics, Logs and Traces (https://news.ycombinator.com/item?id=50235649)
- **Excerpt:** "They have an open source project called Refinery which is a smart sampling proxy that samples successful requests but always forwards errors, slow queries, etc."

## 22. Production Honeycomb Refinery v3.1.0+ users experienced a bug during stress relief where most spans marked 'kept' never reached Honeycomb, undermining tail-sampling reliability under traffic spikes. (2026-10-28)
- **Source:** honeycombio/refinery #1889: Under stress relief most 'kept' spans don't reach Honeycomb (https://github.com/honeycombio/refinery/issues/1889)
- **Excerpt:** "I've seen a significant portion of the spans expected to be sent upstream during stress relief never arrive. Observed in at least one production cluster and reproduced in a test environment."

## 23. Honeycomb's Go logger in Refinery silently discarded transport failures (TLS errors, connection refusals, timeouts) and queue overflows because status code 0 was treated as sampled-out. (2026-11-10)
- **Source:** honeycombio/refinery #1911: Honeycomb logger drops transport errors and queue overflows silently (https://github.com/honeycombio/refinery/issues/1911)
- **Excerpt:** "The honeycomb logger drops every failed log send without telling anyone."

## 24. Developers expressed frustration when Honeycomb deprecated its native Python libraries in favor of OpenTelemetry SDKs, citing worse language-level ergonomics and documentation. (2026-08-23)
- **Source:** HN Comment on Honeycomb Deprecating Native Python SDKs for OTel (https://news.ycombinator.com/item?id=49405281)
- **Excerpt:** "I think the actual APIs kinda smell at the language level, and when Honeycomb decided to lean into otel and deprecate its Python libs I was super sad, cuz HC's libs were _way_ more usable IMO."

## 25. A Better Stack user left for self-hosted monitoring after reporting that Better Stack's free plan kept shrinking and per-incident single Slack threads were replaced by fragmented messages. (2026-09-11)
- **Source:** Show HN: SolidPing — open-source uptime monitoring (https://news.ycombinator.com/item?id=49656831)
- **Excerpt:** "I loved Better Stack, and then the free plan kept getting thinner. What finally pushed me over: incidents used to get one Slack thread each, so an outage lived in one conversation instead of a stream of disconnected messages."

## 26. Counter-signal: Production developers praise Better Stack's MCP server for daily server log search and error resolution, while requesting an accompanying CLI. (2026-09-04)
- **Source:** HN Comment on Ask HN: Who is using MCP in production? (https://news.ycombinator.com/item?id=49565583)
- **Excerpt:** "As a consumer, I use BetterStack's MCP server pretty much daily to search server logs and resolve reported errors - super helpful! But a CLI would be equally useful here."

## 27. Better Stack Kubernetes users on EKS 1.35 report that collector 1.2.2 polls deprecated core/v1 Endpoints, emitting deprecation warnings that get forwarded back into Better Stack logs. (2026-11-18)
- **Source:** BetterStackHQ/collector #201: Cluster-agent uses deprecated Endpoints API on Kubernetes 1.33+ (https://github.com/BetterStackHQ/collector/issues/201)
- **Excerpt:** "Better Stack collector 1.2.2 emits Kubernetes API deprecation warnings because its bundled cluster-agent still collects core/v1 Endpoints."

## 28. Better Stack teams managing dashboards via Terraform report silent configuration drift because logtail_dashboard import mode ignores dashboard_group_id on creation. (2026-11-02)
- **Source:** BetterStackHQ/terraform-provider-logtail #153: dashboard_group_id ignored on create (https://github.com/BetterStackHQ/terraform-provider-logtail/issues/153)
- **Excerpt:** "The dashboard is created without a group, and Terraform never reports the drift."

## 29. Self-hosted SigNoz operators face an unpatchable critical RCE exposure (CVE-2026-116366, CVSS 9.5) because the default supported ClickHouse 25.12 line reached EOL while fixed ClickHouse 26.3+ lines are not yet officially supported. (2026-11-10)
- **Source:** SigNoz/signoz #13504: Default ClickHouse 25.12.5 is EOL and affected by CVE-2026-116366 (https://github.com/SigNoz/signoz/issues/13504)
- **Excerpt:** "As things stand, a self-hosted SigNoz install that follows the supported configuration can't be patched: the default ClickHouse is an end-of-life line that will never get this fix."

## 30. Teams attempting to deploy SigNoz backed by managed ClickHouse Cloud report schema migration failures after the standalone schema migrator was removed. (2026-11-25)
- **Source:** SigNoz/signoz #13743: signoz-otel-collector migrate cannot run against ClickHouse Cloud (https://github.com/SigNoz/signoz/issues/13743)
- **Excerpt:** "Against ClickHouse Cloud, migrate sync up / migrate async up / migrate bootstrap cannot finish, and migrate ready never becomes ready."

## 31. Self-hosted SigNoz users upgrading from v0.133.0 to v0.148.0 report PrepareBatch timeouts in clickhouselogsexporter causing 4-5 minute log ingestion delays despite healthy ClickHouse performance. (2026-10-29)
- **Source:** SigNoz/signoz #13308: clickhouselogsexporter PrepareBatch times out after upgrade (https://github.com/SigNoz/signoz/issues/13308)
- **Excerpt:** "After upgrading from SigNoz v0.133.0 to v0.148.0, the otel collector continuously logs context deadline exceeded errors on the clickhouselogsexporter at the PrepareBatch step for resource fingerprints."

## 32. Counter-signal: Self-hosted practitioners report pairing SigNoz for dashboards, traces, and metrics with Sentry for alerting and session replays because SigNoz's alerting system is weak. (2026-07-24)
- **Source:** HN Comment on Ask HN: What are your current favorite monitoring tools (https://news.ycombinator.com/item?id=49041865)
- **Excerpt:** "SigNoz has great dashboards and trace and metrics monitoring, but its alerting system isn’t great. Sentry is great at alerting me to new issues and it also has other features like JS session replays that are nice."
