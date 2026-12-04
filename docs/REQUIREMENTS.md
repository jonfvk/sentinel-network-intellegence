# Requirements

## Current scope

DEV-001 is a local DNS probe. Accept a hostname and report hostname, outcome, IPv4 or IPv6 addresses returned by the OS resolver, elapsed milliseconds, UTC timestamp and useful error details on failure. Represent the result with JSON-serializable values. Measure elapsed time on both paths with a monotonic clock. Keep dependencies in the Python standard library and run within an apprentice-created virtual environment.

Accept when the apprentice can demonstrate the successful `github.com` lookup and graceful `sentinel-hour-one.invalid.` failure, explain resolver behavior, caching and timing, and record actual results. Record elapsed time as an observation because the host resolver and network influence it. Local setup has zero AWS spend.

## Future targets

| Area | Requirement | Acceptance evidence |
| --- | --- | --- |
| Monitoring | Register authorized endpoints, schedule recurring probes and collect DNS answers, TCP status, TLS handshake and certificate expiration/validation, HTTP status and duration, availability history, incidents and worker/infrastructure health. | A controlled fixture shows registration, recurring results, failure and recovery with historical records. |
| Security | Gate public exposure on authentication, authorization, rate limiting and SSRF controls. Validate destinations after resolution and on redirects, cover IPv4/IPv6 and block metadata and unauthorized private destinations. Use TLS verification, scoped workload identities, secret management and sanitized telemetry. | Review access policy and show safe denial cases in an isolated lab with TLS verification enabled. |
| Performance | Bound connection budgets, concurrency and database pooling. Establish throughput, latency and result freshness targets using baseline evidence. | Report workload, p95 latency, throughput, pool utilization and saturation from an authorized synthetic test. |
| Scalability | Distribute checks across locations and workers with queue backpressure, retries, dead-letter handling and idempotent writes. Bound replicas and nodes. | Record the queue-to-node scaling sequence and verify scale-down and duplicate behavior. |
| Availability | Define API availability and probe freshness SLIs/SLOs, alerting, and measured backup recovery objectives. | Calculate error budgets and verify alerting, rollback and isolated restore with documented RPO/RTO. |
| Cost | Prefer local labs and free/open tooling. Gate billable AWS work on approval, cost estimates and cleanup verification. | Document estimates and runtime, verify resources are removed, and reconcile supplied billing figures. |
| AI | Provide grounded, read-only incident analysis after the core system and observability work. | Evaluate citation accuracy, abstention and rejection of mutation and unauthorized requests. |
