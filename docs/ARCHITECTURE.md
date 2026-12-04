# Architecture

## Current state

The standalone DNS probe calls the host OS resolver from Python and returns a timestamped result. Its terminal entry point prints that result as JSON. Resolver policy and cache behavior belong to the host environment. No API, storage, authentication service or deployed infrastructure exists.

## Target topology

```mermaid
flowchart LR
    User --> Ingress[HTTPS ingress]
    Ingress --> API[FastAPI]
    API --> DB[(PostgreSQL)]
    API --> Cache[(Redis)]
    Scheduler --> Queue[RabbitMQ]
    Queue --> Worker[Regional worker pools]
    Worker --> Endpoint[Authorized endpoints]
    Worker --> DB
    API --> Telemetry[Metrics, logs and traces]
    Worker --> Telemetry
    Queue --> KEDA
    KEDA --> HPA
    HPA --> Worker
    Pending[Unschedulable worker pods] --> Karpenter
    Karpenter --> Nodes[Bounded EC2 capacity]
    Nodes --> Worker
```

Users register authorized targets through authenticated HTTPS. The API enforces endpoint ownership and quotas. The scheduler publishes bounded jobs with stable identifiers. Workers apply destination policy and verify TLS, emit probe timings and write durable results idempotently. PostgreSQL owns monitoring history and incidents. Redis caches reads and RabbitMQ buffers jobs and isolates terminal failures.

Start locally, then package with Docker and run in kind. The temporary EKS environment uses a private workload network, scoped IAM workload identities and a reviewed ingress path. GitHub Actions builds and scans versioned ECR images. Helm packages releases and Argo CD reconciles reviewed desired state. AWS approvals, public exposure controls and workload limits gate deployment.

Queue growth drives KEDA and its HPA. Unschedulable pods trigger Karpenter provisioning when constraints permit. As backlog drains, workers scale down and Karpenter can consolidate idle capacity. Prometheus, Grafana, Loki and Tempo correlate metrics, logs and traces, with OpenTelemetry or Alloy as appropriate for collection and Alertmanager routing actionable alerts. Future AI reads approved, redacted incident evidence and runbooks.

Worker location failure can limit regional coverage. A broker outage can halt dispatch, PostgreSQL can limit result persistence and DNS resolver behavior can differ by location. Bound retries and pools, measure freshness, monitor dependencies and test restore before claiming reliability. Queues improve isolation at the cost of eventual consistency and duplicate handling. Multi-location and multi-AZ designs add recurring spend and operational complexity. Treat this topology as a target and record committed decisions in [ADRs](adr/).
