# Engineering roadmap

Advance when the apprentice demonstrates the prerequisites and acceptance criteria. Each phase has a milestone. Use the failure exercises only in authorized, isolated labs. The mentor keeps the injected cause private during the exercise. Record symptoms, evidence, hypotheses, cause, remediation and recovery verification in the incident record.

## Phase 1 — Application foundation

**Milestone.** A local probe suite and API can measure and schedule checks.

### DEV-001 — Repository initialization and DNS probe

- **Status.** In progress. The scaffold and Codex-assisted DNS implementation exist. Local and mocked checks passed. The apprentice demonstrated both live lookup outcomes. The resolver and timing walkthrough remains pending.
- **Business justification.** Measure whether a hostname resolves and how long the OS resolver takes.
- **Technical requirements.** Define a structured result with hostname, IPv4/IPv6 addresses, outcome, elapsed milliseconds, UTC timestamp and useful error information. Use the OS resolver and a monotonic performance timer. Create and activate a local virtual environment.
- **Learning objectives.** Distinguish resolver behavior from authoritative DNS and elapsed time from wall-clock time.
- **Prerequisites.** Local shell, Git and a Python 3.11 or newer interpreter.
- **Acceptance criteria.** Show recorded results for github.com and sentinel-hour-one.invalid., with a graceful failure and JSON-serializable output.
- **Troubleshooting exercise.** Compare repeated timings and diagnose controlled resolution failure without assuming every slow lookup reaches a DNS server.
- **Documentation.** [Official reference](https://docs.python.org/3/library/socket.html#socket.getaddrinfo).

**First assignment.** From the repository root activate the existing virtual environment with `source .venv/bin/activate` and check `python --version`. Read `probe_dns()` in `src/sentinel/probes/dns.py`. Run `python src/sentinel/probes/dns.py github.com` and `python src/sentinel/probes/dns.py sentinel-hour-one.invalid.` in the terminal. Record the outputs and explain which fields differ, why both attempts are timed, and why the elapsed value measures application-observed resolution. See [Python venv](https://docs.python.org/3/library/venv.html), [performance timer](https://docs.python.org/3/library/time.html#time.perf_counter), [datetime](https://docs.python.org/3/library/datetime.html) and [JSON](https://docs.python.org/3/library/json.html).

### DEV-002 — TCP connectivity probe

- **Status.** Pending.
- **Business justification.** Isolate reachability failures from higher-layer outages.
- **Technical requirements.** Connect to an authorized host and port with a bounded timeout and record connection timing.
- **Learning objectives.** Explain refusal versus timeout.
- **Prerequisites.** DEV-001.
- **Acceptance criteria.** Demonstrate success and refusal against local listeners.
- **Troubleshooting exercise.** Stop a local listener and classify the evidence.
- **Documentation.** [Official reference](https://docs.python.org/3/library/socket.html).

### DEV-003 — TLS handshake and certificate inspection

- **Status.** Pending.
- **Business justification.** Identify broken trust and expiring certificates.
- **Technical requirements.** Preserve verification and SNI, record handshake duration and certificate expiry.
- **Learning objectives.** Explain hostname validation and trust chains.
- **Prerequisites.** DEV-002.
- **Acceptance criteria.** Demonstrate a trusted connection and a classified validation failure.
- **Troubleshooting exercise.** Investigate an isolated certificate validation failure.
- **Documentation.** [Official reference](https://docs.python.org/3/library/ssl.html).

### DEV-004 — HTTP availability probe

- **Status.** Pending.
- **Business justification.** Measure application availability after the transport succeeds.
- **Technical requirements.** Record status, timing and bounded timeout against local fixtures, define redirect behavior.
- **Learning objectives.** Separate HTTP errors from transport errors.
- **Prerequisites.** DEV-003.
- **Acceptance criteria.** Show local success, non-success and timeout outputs.
- **Troubleshooting exercise.** Diagnose a slow local handler.
- **Documentation.** [Official reference](https://docs.python.org/3/library/http.client.html).

### DEV-005 — Structured JSON output and CLI

- **Status.** Pending.
- **Business justification.** Give humans and automation a stable probe interface.
- **Technical requirements.** Define versionable JSON fields and CLI argument and exit behavior.
- **Learning objectives.** Explain serialization and exit status.
- **Prerequisites.** DEV-004.
- **Acceptance criteria.** Run each probe from the CLI and parse stdout as JSON.
- **Troubleshooting exercise.** Diagnose malformed input or mixed output streams.
- **Documentation.** [Official reference](https://docs.python.org/3/library/argparse.html).

### DEV-006 — Error handling and automated tests

- **Status.** Pending.
- **Business justification.** Catch regressions without relying on live endpoints.
- **Technical requirements.** Use pytest fixtures and mock network boundaries for success and failure cases.
- **Learning objectives.** Distinguish unit and integration tests.
- **Prerequisites.** DEV-005.
- **Acceptance criteria.** Run a reproducible offline suite covering all probe types and failures.
- **Troubleshooting exercise.** Diagnose a failing test from its traceback.
- **Documentation.** [Official reference](https://docs.pytest.org/en/stable/).

### DEV-007 — FastAPI application

- **Status.** Pending.
- **Business justification.** Provide a local REST interface for registered endpoints and results.
- **Technical requirements.** Define request and response models, endpoint registration and result retrieval with local storage.
- **Learning objectives.** Explain validation, HTTP status and API contracts.
- **Prerequisites.** DEV-006.
- **Acceptance criteria.** Demonstrate registration, retrieval and invalid input handling locally.
- **Troubleshooting exercise.** Trace an invalid request through validation.
- **Documentation.** [Official reference](https://fastapi.tiangolo.com/tutorial/).

### DEV-008 — Basic monitoring scheduler

- **Status.** Pending.
- **Business justification.** Run recurring checks and surface changes in availability.
- **Technical requirements.** Add bounded scheduling, overlap rules, in-memory history and basic incident transitions.
- **Learning objectives.** Explain cadence, drift and cancellation.
- **Prerequisites.** DEV-007.
- **Acceptance criteria.** Show repeated checks and one down/recovery sequence against a controlled fixture.
- **Troubleshooting exercise.** Investigate a slow check crossing its next scheduled time.
- **Documentation.** [Official reference](https://docs.python.org/3/library/asyncio.html).

## Phase 2 — Containerization

**Milestone.** A reproducible local stack persists results across restarts.

### DEV-009 — Dockerfile fundamentals

- **Status.** Pending.
- **Business justification.** Make Sentinel portable across developer machines.
- **Technical requirements.** Build a local image with a non-root runtime and defined entry point.
- **Learning objectives.** Explain layers, build context and Linux process signals.
- **Prerequisites.** DEV-008.
- **Acceptance criteria.** Build and run the image and demonstrate graceful shutdown.
- **Troubleshooting exercise.** Diagnose a port mapping error with Docker and Bash tools.
- **Documentation.** [Official reference](https://docs.docker.com/build/concepts/dockerfile/).

### DEV-010 — Multi-stage builds

- **Status.** Pending.
- **Business justification.** Shrink the runtime image and reduce its attack surface.
- **Technical requirements.** Separate build and runtime stages and exclude build-only tools.
- **Learning objectives.** Explain caching and image layer inspection.
- **Prerequisites.** DEV-009.
- **Acceptance criteria.** Compare image sizes and run the same smoke check.
- **Troubleshooting exercise.** Diagnose a missing runtime artifact.
- **Documentation.** [Official reference](https://docs.docker.com/build/building/multi-stage/).

### DEV-011 — Docker Compose

- **Status.** Pending.
- **Business justification.** Start cooperating services consistently.
- **Technical requirements.** Define local API and database services with explicit configuration.
- **Learning objectives.** Explain service lifecycle and environment injection.
- **Prerequisites.** DEV-010.
- **Acceptance criteria.** Bring the stack up twice and inspect service health and logs.
- **Troubleshooting exercise.** Diagnose a misconfigured service dependency.
- **Documentation.** [Official reference](https://docs.docker.com/compose/).

### DEV-012 — PostgreSQL integration

- **Status.** Pending.
- **Business justification.** Persist registrations, results and incidents.
- **Technical requirements.** Create schema and migrations, transactions and bounded connection pooling.
- **Learning objectives.** Explain constraints, indexing and transaction boundaries.
- **Prerequisites.** DEV-011.
- **Acceptance criteria.** Restart the API and retrieve stored results and incidents.
- **Troubleshooting exercise.** Diagnose database connectivity using logs and connection evidence.
- **Documentation.** [Official reference](https://www.postgresql.org/docs/).

### DEV-013 — Container networking and DNS

- **Status.** Pending.
- **Business justification.** Keep service traffic routable and database access scoped.
- **Technical requirements.** Use Compose service discovery and a private database network.
- **Learning objectives.** Explain container DNS, routing and published ports.
- **Prerequisites.** DEV-012.
- **Acceptance criteria.** Resolve the database from the API and verify host exposure policy.
- **Troubleshooting exercise.** Diagnose failed container name resolution.
- **Documentation.** [Official reference](https://docs.docker.com/engine/network/).

### DEV-014 — Persistent volumes and health checks

- **Status.** Pending.
- **Business justification.** Keep data and detect startup or runtime degradation.
- **Technical requirements.** Attach a named database volume and implement meaningful health checks.
- **Learning objectives.** Explain persistence and readiness during initialization.
- **Prerequisites.** DEV-013.
- **Acceptance criteria.** Recreate containers and prove data survives and health changes.
- **Troubleshooting exercise.** Investigate an unhealthy service during database startup.
- **Documentation.** [Official reference](https://docs.docker.com/engine/storage/volumes/).

## Phase 3 — Terraform and AWS

**Milestone.** A costed and repeatable temporary AWS deployment serves the application.

### DEV-015 — Terraform fundamentals and remote state

- **Status.** Pending.
- **Business justification.** Make infrastructure changes reviewable and reproducible.
- **Technical requirements.** Use providers, variables, outputs, modules, isolated environments and remote state with locking. Practice plan, apply and destroy with a disposable local exercise before approved cloud work.
- **Learning objectives.** Explain lifecycle, locking and drift.
- **Prerequisites.** DEV-014.
- **Acceptance criteria.** Show reviewed plans, isolated state, lifecycle evidence and a locking or contention exercise.
- **Troubleshooting exercise.** Diagnose state locking and detect deliberate lab drift.
- **Documentation.** [Official reference](https://developer.hashicorp.com/terraform/docs).

### DEV-016 — VPC and subnet architecture

- **Status.** Pending.
- **Business justification.** Design segmented cloud deployment environments.
- **Technical requirements.** Model public/private subnets across availability zones and document NAT, endpoints and Transit Gateway tradeoffs via a route-table exercise.
- **Learning objectives.** Explain VPC boundaries and centralized routing.
- **Prerequisites.** DEV-015.
- **Acceptance criteria.** Produce a topology and peer-reviewed subnet and Transit Gateway route walkthrough.
- **Troubleshooting exercise.** Diagnose a diagrammed overlapping CIDR or missing propagation.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html).

### DEV-017 — Routing and security groups

- **Status.** Pending.
- **Business justification.** Ensure only required traffic paths are reachable.
- **Technical requirements.** Model route tables, internet gateway, optional NAT gateway and least-privilege security groups.
- **Learning objectives.** Distinguish routing from stateful filtering.
- **Prerequisites.** DEV-016.
- **Acceptance criteria.** Validate a reachability matrix through reviewed plans or approved lab evidence.
- **Troubleshooting exercise.** Diagnose incorrect VPC routing.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html).

### DEV-018 — EC2 deployment

- **Status.** Pending.
- **Business justification.** Establish a baseline cloud runtime and cost model.
- **Technical requirements.** Plan a temporary EC2 deployment with EBS and CloudWatch. Compare EBS, EFS, S3 and instance storage with persistence and access-pattern exercises.
- **Learning objectives.** Explain storage lifecycles and compute ownership.
- **Prerequisites.** DEV-017.
- **Acceptance criteria.** Show approved smoke and cleanup evidence plus a storage decision matrix.
- **Troubleshooting exercise.** Diagnose startup or volume mount failures from logs.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html).

### DEV-019 — IAM workload permissions

- **Status.** Pending.
- **Business justification.** Replace long-lived keys with scoped identities.
- **Technical requirements.** Use an instance role, resource-scoped permissions and Secrets Manager or Parameter Store.
- **Learning objectives.** Explain credential delivery and policy evaluation.
- **Prerequisites.** DEV-018.
- **Acceptance criteria.** Demonstrate allowed and denied lab actions without static AWS keys.
- **Troubleshooting exercise.** Investigate IAM AccessDenied using identity and policy evidence.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html).

### DEV-020 — S3 and VPC endpoints

- **Status.** Pending.
- **Business justification.** Access object storage from a private subnet.
- **Technical requirements.** Plan a private S3 bucket and gateway endpoint, route table associations and policies.
- **Learning objectives.** Explain endpoint routing, resource policy and IAM interactions.
- **Prerequisites.** DEV-019.
- **Acceptance criteria.** Show approved private access and verify an unauthorized request is denied.
- **Troubleshooting exercise.** Diagnose an S3 endpoint routing or policy issue.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html).

### DEV-021 — ECR and image deployment

- **Status.** Pending.
- **Business justification.** Distribute traceable images to AWS workloads.
- **Technical requirements.** Publish an immutable image version and pull it using a workload role.
- **Learning objectives.** Explain registry authentication, tags and digests.
- **Prerequisites.** DEV-020.
- **Acceptance criteria.** Deploy the reviewed digest and prove its provenance and cleanup.
- **Troubleshooting exercise.** Diagnose ECR authentication failure.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html).

### DEV-022 — Load balancing and HTTPS

- **Status.** Pending.
- **Business justification.** Serve encrypted traffic with controlled ingress.
- **Technical requirements.** Plan an ALB, target health checks, Route 53 and ACM. Keep exposure private until public API requirements pass.
- **Learning objectives.** Explain TLS termination, DNS and target registration.
- **Prerequisites.** DEV-021.
- **Acceptance criteria.** Show an approved HTTPS smoke check, health evidence and cleanup.
- **Troubleshooting exercise.** Diagnose an unhealthy target or DNS/certificate mismatch.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/introduction.html).

## Phase 4 — CI/CD

**Milestone.** Changes are reviewed, tested, scanned and published with scoped identity.

### DEV-023 — Git branching and pull requests

- **Status.** Pending.
- **Business justification.** Make changes and evidence reviewable.
- **Technical requirements.** Use Git branches and a GitHub pull request with scoped commits and a review checklist.
- **Learning objectives.** Explain diffs, merge history and rollback choices.
- **Prerequisites.** DEV-022.
- **Acceptance criteria.** Review and merge a small change with test evidence.
- **Troubleshooting exercise.** Investigate a merge conflict and justify the resolution.
- **Documentation.** [Official reference](https://docs.github.com/en/pull-requests).

### DEV-024 — Automated Python testing

- **Status.** Pending.
- **Business justification.** Give every change a repeatable feedback loop.
- **Technical requirements.** Run pytest in GitHub Actions on pull requests and preserve diagnostic output.
- **Learning objectives.** Explain runner isolation and reproducibility.
- **Prerequisites.** DEV-023.
- **Acceptance criteria.** Show one failing run and one passing run after correction.
- **Troubleshooting exercise.** Diagnose failed dependency setup or test collection.
- **Documentation.** [Official reference](https://docs.github.com/en/actions).

### DEV-025 — GitHub Actions build pipeline

- **Status.** Pending.
- **Business justification.** Build reproducible, traceable images from commits.
- **Technical requirements.** Build and version images from reviewed revisions and record artifact metadata.
- **Learning objectives.** Connect commits, tags and digests.
- **Prerequisites.** DEV-024.
- **Acceptance criteria.** Map an image artifact back to the exact reviewed commit.
- **Troubleshooting exercise.** Diagnose a failed build workflow from job logs.
- **Documentation.** [Official reference](https://docs.github.com/en/actions).

### DEV-026 — Trivy vulnerability scanning

- **Status.** Pending.
- **Business justification.** Gate releases on documented risk policy.
- **Technical requirements.** Scan images with Trivy and document severity thresholds and exceptions.
- **Learning objectives.** Explain findings, false positives and remediation.
- **Prerequisites.** DEV-025.
- **Acceptance criteria.** Show a scan result and an example of a gate decision using a fixture.
- **Troubleshooting exercise.** Investigate a blocked build and identify the dependency origin.
- **Documentation.** [Official reference](https://trivy.dev/latest/docs/).

### DEV-027 — OIDC authentication to AWS

- **Status.** Pending.
- **Business justification.** Use short-lived, scoped CI credentials.
- **Technical requirements.** Scope GitHub Actions OIDC trust to intended repo and environment and narrow role permissions.
- **Learning objectives.** Explain identity federation and claim conditions.
- **Prerequisites.** DEV-026.
- **Acceptance criteria.** Show approved allowed and denied role assumption paths.
- **Troubleshooting exercise.** Diagnose a subject or audience mismatch.
- **Documentation.** [Official reference](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws).

### DEV-028 — Automated image publishing and deployment

- **Status.** Pending.
- **Business justification.** Deliver releases and roll back predictably.
- **Technical requirements.** Publish approved digests and deploy through a gated environment with a rollback procedure.
- **Learning objectives.** Explain CI versus delivery and artifact promotion.
- **Prerequisites.** DEV-027.
- **Acceptance criteria.** Trace a release into the lab and restore a previous digest.
- **Troubleshooting exercise.** Investigate a failed deployment and verify rollback.
- **Documentation.** [Official reference](https://docs.github.com/en/actions).

## Phase 5 — Kubernetes and GitOps

**Milestone.** The workload reconciles declaratively on kind and an approved EKS lab.

### DEV-029 — Local kind cluster

- **Status.** Pending.
- **Business justification.** Exercise Kubernetes without cloud spend.
- **Technical requirements.** Build a local kind cluster and use namespaces, contexts and basic kubectl diagnostics.
- **Learning objectives.** Explain cluster components and namespace scope.
- **Prerequisites.** DEV-028, DEV-014.
- **Acceptance criteria.** Create and remove a lab cluster and inspect node and namespace state.
- **Troubleshooting exercise.** Diagnose a wrong kubectl context.
- **Documentation.** [Official reference](https://kind.sigs.k8s.io/docs/user/quick-start/).

### DEV-030 — Pods and deployments

- **Status.** Pending.
- **Business justification.** Manage workload replicas and rollouts.
- **Technical requirements.** Deploy Sentinel with Pods, Deployment and ReplicaSets, then perform a rolling update and rollback.
- **Learning objectives.** Explain reconciliation and controller ownership.
- **Prerequisites.** DEV-029.
- **Acceptance criteria.** Show a rollout, replica replacement and rollback.
- **Troubleshooting exercise.** Investigate ImagePullBackOff and CrashLoopBackOff.
- **Documentation.** [Official reference](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/).

### DEV-031 — Services and Kubernetes DNS

- **Status.** Pending.
- **Business justification.** Provide stable in-cluster discovery.
- **Technical requirements.** Create Services, inspect EndpointSlices and CoreDNS, and test a network policy on an enforcing CNI.
- **Learning objectives.** Explain selectors, cluster DNS and network policy boundaries.
- **Prerequisites.** DEV-030.
- **Acceptance criteria.** Reach the Service from an authorized pod, and demonstrate denied traffic.
- **Troubleshooting exercise.** Diagnose an incorrect selector and CoreDNS resolution failure.
- **Documentation.** [Official reference](https://kubernetes.io/docs/concepts/services-networking/).

### DEV-032 — ConfigMaps and Secrets

- **Status.** Pending.
- **Business justification.** Separate runtime configuration and secrets from images.
- **Technical requirements.** Use ConfigMaps, Secrets and namespace RBAC with least privilege.
- **Learning objectives.** Explain secret handling and API access boundaries.
- **Prerequisites.** DEV-031.
- **Acceptance criteria.** Show configuration injection and an unauthorized read denial with synthetic values.
- **Troubleshooting exercise.** Diagnose a missing configuration reference.
- **Documentation.** [Official reference](https://kubernetes.io/docs/concepts/configuration/).

### DEV-033 — Probes and resource limits

- **Status.** Pending.
- **Business justification.** Route requests to ready pods and constrain resource use.
- **Technical requirements.** Set startup, readiness and liveness probes and CPU/memory requests and limits.
- **Learning objectives.** Explain scheduling signals and health failure modes.
- **Prerequisites.** DEV-032.
- **Acceptance criteria.** Observe readiness during startup and collect events for resource limits.
- **Troubleshooting exercise.** Investigate Pending pods and OOMKilled containers.
- **Documentation.** [Official reference](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/).

### DEV-034 — Persistent storage

- **Status.** Pending.
- **Business justification.** Preserve database data across pod replacement.
- **Technical requirements.** Exercise PVs, PVCs, StorageClasses and a PostgreSQL StatefulSet.
- **Learning objectives.** Explain identity, binding and data failure domains.
- **Prerequisites.** DEV-033.
- **Acceptance criteria.** Replace a pod and verify retained data and explain reclaim behavior.
- **Troubleshooting exercise.** Diagnose an unbound PVC.
- **Documentation.** [Official reference](https://kubernetes.io/docs/concepts/storage/persistent-volumes/).

### DEV-035 — Ingress

- **Status.** Pending.
- **Business justification.** Route HTTP requests by host and path.
- **Technical requirements.** Deploy a supported Ingress controller locally and configure routing, TLS and backend readiness.
- **Learning objectives.** Explain controller versus Ingress resource and cloud load-balancer mapping.
- **Prerequisites.** DEV-034.
- **Acceptance criteria.** Show a successful TLS request and a routing failure with evidence.
- **Troubleshooting exercise.** Trace a failing ingress request through controller, Service and endpoints.
- **Documentation.** [Official reference](https://kubernetes.io/docs/concepts/services-networking/ingress/).

### DEV-036 — Helm packaging

- **Status.** Pending.
- **Business justification.** Package releases with environment-specific settings.
- **Technical requirements.** Template the workload, validate values and exercise upgrade and rollback.
- **Learning objectives.** Explain release revisions and rendering.
- **Prerequisites.** DEV-035.
- **Acceptance criteria.** Render two environments and demonstrate revision rollback.
- **Troubleshooting exercise.** Diagnose a Helm template or values error.
- **Documentation.** [Official reference](https://helm.sh/docs/).

### DEV-037 — ArgoCD GitOps

- **Status.** Pending.
- **Business justification.** Reconcile desired state and detect drift.
- **Technical requirements.** Use declarative Argo CD configuration and environment settings with scoped permissions.
- **Learning objectives.** Explain sync, health, reconciliation and source precedence.
- **Prerequisites.** DEV-036.
- **Acceptance criteria.** Demonstrate drift detection and Git-driven recovery.
- **Troubleshooting exercise.** Investigate a synchronization failure using events and app status.
- **Documentation.** [Official reference](https://argo-cd.readthedocs.io/).

### DEV-038 — Amazon EKS provisioning

- **Status.** Pending.
- **Business justification.** Validate cloud Kubernetes and workload identity.
- **Technical requirements.** Plan a temporary EKS environment, private subnet networking, RBAC and EKS workload identity, then deploy through GitOps with approval.
- **Learning objectives.** Explain managed control plane, node responsibility and identity.
- **Prerequisites.** DEV-037, DEV-028, DEV-022.
- **Acceptance criteria.** Show costed deployment, scoped AWS access, smoke check and cleanup.
- **Troubleshooting exercise.** Diagnose workload identity or cloud load balancer failure.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/eks/latest/userguide/what-is-eks.html).

## Phase 6 — Distributed processing and scaling

**Milestone.** Queue-driven workers scale under bounded test load.

### DEV-039 — RabbitMQ integration

- **Status.** Pending.
- **Business justification.** Decouple scheduling from execution.
- **Technical requirements.** Define durable queues, publisher confirms and bounded prefetch. Compare RabbitMQ with SQS visibility timeouts, delivery and operations using a paper exercise or approved lab.
- **Learning objectives.** Explain acknowledgments, delivery guarantees and backpressure.
- **Prerequisites.** DEV-038.
- **Acceptance criteria.** Show accepted messages survive an approved broker restart and explain SQS tradeoffs.
- **Troubleshooting exercise.** Investigate growing backlog using publish, consume and acknowledgment rates.
- **Documentation.** [Official reference](https://www.rabbitmq.com/docs).

### DEV-040 — Worker microservices

- **Status.** Pending.
- **Business justification.** Run asynchronous probes across workers and locations.
- **Technical requirements.** Define job identity, worker pools, location metadata, graceful stop and bounded database connections.
- **Learning objectives.** Explain duplicate delivery, concurrency and partial failure.
- **Prerequisites.** DEV-039.
- **Acceptance criteria.** Process synthetic jobs with multiple workers and prove single durable result per job identity.
- **Troubleshooting exercise.** Diagnose database connection exhaustion under controlled concurrency.
- **Documentation.** [Official reference](https://www.rabbitmq.com/docs/consumers).

### DEV-041 — Retries and dead-letter queues

- **Status.** Pending.
- **Business justification.** Recover transient errors while isolating poison jobs.
- **Technical requirements.** Add bounded retries with jitter, terminal classifications and a dead-letter queue. Document replay and idempotency.
- **Learning objectives.** Explain retry amplification and duplicate side effects.
- **Prerequisites.** DEV-040.
- **Acceptance criteria.** Show transient recovery and terminal dead-lettering without duplicate results.
- **Troubleshooting exercise.** Investigate repeated redelivery and prove remediation.
- **Documentation.** [Official reference](https://www.rabbitmq.com/docs/dlx).

### DEV-042 — Redis caching

- **Status.** Pending.
- **Business justification.** Reduce repeated reads without corrupting durable state.
- **Technical requirements.** Define keys, TTL, invalidation and fallback behavior.
- **Learning objectives.** Explain staleness, eviction and cache stampedes.
- **Prerequisites.** DEV-041.
- **Acceptance criteria.** Measure hit behavior and verify correct reads after cache loss.
- **Troubleshooting exercise.** Diagnose stale cache data after a result update.
- **Documentation.** [Official reference](https://redis.io/docs/latest/).

### DEV-043 — Horizontal Pod Autoscaler

- **Status.** Pending.
- **Business justification.** Scale a resource-bound workload using measurable demand.
- **Technical requirements.** Configure metrics, requests, replicas and stabilization bounds on a sample workload.
- **Learning objectives.** Explain utilization targets and control loops.
- **Prerequisites.** DEV-042.
- **Acceptance criteria.** Record scaling up and down with resource metrics.
- **Troubleshooting exercise.** Diagnose missing metrics or absent resource requests.
- **Documentation.** [Official reference](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/).

### DEV-044 — KEDA event-driven scaling

- **Status.** Pending.
- **Business justification.** Match worker capacity to queue demand.
- **Technical requirements.** Set bounded RabbitMQ scaling thresholds and cooldown with clear ownership of the generated HPA.
- **Learning objectives.** Explain backlog, polling and scale-to-zero behavior.
- **Prerequisites.** DEV-043, DEV-041.
- **Acceptance criteria.** Correlate queue depth with worker replica changes and recovery.
- **Troubleshooting exercise.** Investigate a failed scaler with trigger status, credentials and metrics evidence.
- **Documentation.** [Official reference](https://keda.sh/docs/).

### DEV-045 — Karpenter node provisioning

- **Status.** Pending.
- **Business justification.** Add node capacity when pods cannot schedule.
- **Technical requirements.** Define bounded NodePools and EC2NodeClasses, plus scheduling, taints, tolerations and affinity exercises.
- **Learning objectives.** Explain constraints, instance selection, topology and unschedulable pods.
- **Prerequisites.** DEV-044, DEV-038.
- **Acceptance criteria.** With approval, correlate Pending events to provisioned EC2 capacity and scheduled workers.
- **Troubleshooting exercise.** Diagnose a provisioning failure from events and constraints.
- **Documentation.** [Official reference](https://karpenter.sh/docs/).

### DEV-046 — Node consolidation and cost optimization

- **Status.** Pending.
- **Business justification.** Remove idle capacity and evaluate interruption risk.
- **Technical requirements.** Compare Spot and On-Demand, configure disruption budgets, consolidation and workload safeguards.
- **Learning objectives.** Explain interruption and eviction tradeoffs.
- **Prerequisites.** DEV-045.
- **Acceptance criteria.** Show safe scale-down, disruption evidence and cleanup verification.
- **Troubleshooting exercise.** Investigate a node blocked from consolidation.
- **Documentation.** [Official reference](https://karpenter.sh/docs/concepts/disruption/).

### DEV-047 — Load testing and capacity measurement

- **Status.** Pending.
- **Business justification.** Establish measured safe operating limits.
- **Technical requirements.** Use k6 or Locust with authorized synthetic targets, staged rates and backlog/latency measurements.
- **Learning objectives.** Explain saturation, tail latency and throughput.
- **Prerequisites.** DEV-046, DEV-045.
- **Acceptance criteria.** Record repeatable results, workload parameters and bottlenecks.
- **Troubleshooting exercise.** Diagnose whether queue throughput or database pooling limits execution.
- **Documentation.** [Official reference](https://grafana.com/docs/k6/latest/).

## Phase 7 — Observability and SRE

**Milestone.** The operator can detect, investigate and recover from failures using evidence.

### DEV-048 — Prometheus metrics

- **Status.** Pending.
- **Business justification.** Measure probe and worker health.
- **Technical requirements.** Expose low-cardinality metrics and configure Prometheus and Blackbox Exporter for owned endpoints.
- **Learning objectives.** Explain counters, histograms, labels and scrape health.
- **Prerequisites.** DEV-047.
- **Acceptance criteria.** Show probe metrics and scrape status with a sample query.
- **Troubleshooting exercise.** Diagnose a Prometheus scrape failure.
- **Documentation.** [Official reference](https://prometheus.io/docs/).

### DEV-049 — Grafana dashboards

- **Status.** Pending.
- **Business justification.** Make health and capacity visible.
- **Technical requirements.** Chart availability, probe latency, queue depth, work throughput and worker health.
- **Learning objectives.** Explain dashboard aggregation and units.
- **Prerequisites.** DEV-048.
- **Acceptance criteria.** Read a synthetic traffic change correctly from the dashboard.
- **Troubleshooting exercise.** Diagnose a misleading aggregation or metric unit.
- **Documentation.** [Official reference](https://grafana.com/docs/grafana/latest/).

### DEV-050 — Loki centralized logging

- **Status.** Pending.
- **Business justification.** Connect operational events across components.
- **Technical requirements.** Emit structured logs with correlation identifiers and collect into Loki using Grafana Alloy or OpenTelemetry Collector.
- **Learning objectives.** Explain label cardinality and redaction.
- **Prerequisites.** DEV-049.
- **Acceptance criteria.** Find related API and worker logs for one job without sensitive fields.
- **Troubleshooting exercise.** Investigate a Loki ingestion failure.
- **Documentation.** [Official reference](https://grafana.com/docs/loki/latest/).

### DEV-051 — OpenTelemetry instrumentation

- **Status.** Pending.
- **Business justification.** Trace a monitoring job across boundaries.
- **Technical requirements.** Instrument API and workers, propagate trace context over messages and configure a collector.
- **Learning objectives.** Explain spans, context and sampling.
- **Prerequisites.** DEV-050.
- **Acceptance criteria.** Capture linked spans across HTTP and queue processing.
- **Troubleshooting exercise.** Diagnose missing context propagation.
- **Documentation.** [Official reference](https://opentelemetry.io/docs/).

### DEV-052 — Tempo distributed tracing

- **Status.** Pending.
- **Business justification.** Retrieve traces during incident investigation.
- **Technical requirements.** Export traces to Tempo and correlate them with logs in Grafana.
- **Learning objectives.** Explain trace storage, sampling and duration breakdown.
- **Prerequisites.** DEV-051.
- **Acceptance criteria.** Use one trace ID to identify a synthetic latency source.
- **Troubleshooting exercise.** Investigate a distributed tracing export failure.
- **Documentation.** [Official reference](https://grafana.com/docs/tempo/latest/).

### DEV-053 — Alertmanager

- **Status.** Pending.
- **Business justification.** Notify operators about actionable symptoms.
- **Technical requirements.** Route, group and deduplicate lab alerts with documented severity and ownership.
- **Learning objectives.** Explain alert rules, grouping and silences.
- **Prerequisites.** DEV-052, DEV-048.
- **Acceptance criteria.** Demonstrate one alert firing, routing and resolving.
- **Troubleshooting exercise.** Diagnose an alert that fires without a notification.
- **Documentation.** [Official reference](https://prometheus.io/docs/alerting/latest/alertmanager/).

### DEV-054 — SLIs, SLOs and error budgets

- **Status.** Pending.
- **Business justification.** Evaluate customer-visible reliability against a target.
- **Technical requirements.** Define availability and result freshness SLIs, windows, objectives and error-budget queries.
- **Learning objectives.** Explain valid events, burn rate and measurement gaps.
- **Prerequisites.** DEV-053.
- **Acceptance criteria.** Calculate a budget and test a burn signal with synthetic data.
- **Troubleshooting exercise.** Diagnose misleading SLI data due to missing or excluded events.
- **Documentation.** [Official reference](https://sre.google/workbook/implementing-slos/).

### DEV-055 — Controlled failure exercises

- **Status.** Pending.
- **Business justification.** Practice incident investigation with incomplete information.
- **Technical requirements.** Inject authorized isolated faults and record symptoms, evidence, hypotheses, remediation and recovery.
- **Learning objectives.** Explain triage and hypothesis-driven diagnosis.
- **Prerequisites.** DEV-054, DEV-053.
- **Acceptance criteria.** Produce a complete incident report from a blind exercise.
- **Troubleshooting exercise.** Investigate an undisclosed fault chosen by the mentor.
- **Documentation.** [Official reference](https://sre.google/workbook/incident-response/).

### DEV-056 — Backup and disaster recovery

- **Status.** Pending.
- **Business justification.** Recover monitoring history after data loss.
- **Technical requirements.** Back up PostgreSQL and restore into an isolated environment. Measure recovery time and data loss against draft targets.
- **Learning objectives.** Explain recovery time and recovery point objectives.
- **Prerequisites.** DEV-055, DEV-034.
- **Acceptance criteria.** Validate restored data and record measured RTO/RPO evidence.
- **Troubleshooting exercise.** Diagnose a restore with missing data or incompatible schema.
- **Documentation.** [Official reference](https://www.postgresql.org/docs/current/backup.html).

### DEV-057 — Incident management and runbooks

- **Status.** Pending.
- **Business justification.** Make recovery repeatable and account for cost incidents.
- **Technical requirements.** Document ownership, communications, escalation, remediation, recovery and billing verification.
- **Learning objectives.** Explain severity, incident roles and follow-up actions.
- **Prerequisites.** DEV-056.
- **Acceptance criteria.** Execute a runbook in a tabletop exercise and record improvements.
- **Troubleshooting exercise.** Investigate an unexpected AWS cost using a synthetic bill and trace resource ownership.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html).

## Phase 8 — AI and portfolio readiness

**Milestone.** Read-only incident support and portfolio evidence are ready for review.

### DEV-058 — AI incident analysis

- **Status.** Pending.
- **Business justification.** Summarize incident evidence for human responders.
- **Technical requirements.** Prototype incident summarization with Ollama or separately approved Bedrock using sanitized synthetic evidence.
- **Learning objectives.** Explain hallucination and evidence attribution.
- **Prerequisites.** DEV-057.
- **Acceptance criteria.** Compare a generated summary to incident evidence and flag unsupported claims.
- **Troubleshooting exercise.** Investigate a misleading summary from incomplete telemetry.
- **Documentation.** [Official reference](https://docs.ollama.com/).

### DEV-059 — Read-only AI investigation tools

- **Status.** Pending.
- **Business justification.** Let responders query approved signals without granting change permissions.
- **Technical requirements.** Scope tools to approved telemetry and test authorization, audit and redaction.
- **Learning objectives.** Explain trust boundaries and least privilege for AI tools.
- **Prerequisites.** DEV-058.
- **Acceptance criteria.** Show allowed retrieval and rejection of both mutation and unauthorized access.
- **Troubleshooting exercise.** Investigate unauthorized tool requests using audit evidence.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/bedrock/latest/userguide/security.html).

### DEV-060 — Runbook retrieval and grounding

- **Status.** Pending.
- **Business justification.** Ground incident suggestions in owned procedures.
- **Technical requirements.** Build retrieval for approved runbooks and require source citations or abstention when evidence is missing.
- **Learning objectives.** Explain retrieval quality and stale sources.
- **Prerequisites.** DEV-059.
- **Acceptance criteria.** Retrieve relevant guidance and cite the correct version on a fixed case.
- **Troubleshooting exercise.** Investigate stale or irrelevant retrieval results.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html).

### DEV-061 — AI evaluation

- **Status.** Pending.
- **Business justification.** Measure the quality and safety of AI assistance.
- **Technical requirements.** Build a labeled evaluation set for accuracy, abstention, grounding and unauthorized requests.
- **Learning objectives.** Explain reproducible evaluation and failure categories.
- **Prerequisites.** DEV-060.
- **Acceptance criteria.** Report measured results with examples and acceptance thresholds.
- **Troubleshooting exercise.** Diagnose a failed grounding or authorization case.
- **Documentation.** [Official reference](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html).

### DEV-062 — Final scalability demonstration

- **Status.** Pending.
- **Business justification.** Show end-to-end scaling, diagnosis and recovery.
- **Technical requirements.** Use the gated 16-step demonstration below with staged synthetic jobs and approved AWS limits.
- **Learning objectives.** Explain the full queue-to-node chain and eventual scale-down.
- **Prerequisites.** DEV-061, DEV-028, DEV-038, DEV-041, DEV-044, DEV-045, DEV-046, DEV-047, DEV-052, DEV-057.
- **Acceptance criteria.** Collect timestamped evidence for all 16 steps and record actual costs when supplied.
- **Troubleshooting exercise.** Investigate an undisclosed lab failure and verify CI/GitOps recovery.
- **Documentation.** [Official reference](https://karpenter.sh/docs/).

### DEV-063 — Security and architecture review

- **Status.** Pending.
- **Business justification.** Validate production-readiness gaps before any public exposure.
- **Technical requirements.** Review auth, rate limits, redirect and resolved-address SSRF controls, cloud identity, telemetry, reliability and cost boundaries.
- **Learning objectives.** Explain tradeoffs and residual risks.
- **Prerequisites.** DEV-062.
- **Acceptance criteria.** Record review findings, closure evidence and exposure decision.
- **Troubleshooting exercise.** Diagnose a denied request using controlled defensive tests.
- **Documentation.** [Official reference](https://owasp.org/www-project-cheat-sheets/).

### DEV-064 — Portfolio documentation and interview preparation

- **Status.** Pending.
- **Business justification.** Show credible personal engineering work and operational judgment.
- **Technical requirements.** Publish sanitized design, results, incident evidence and tradeoffs, and practice explaining the system.
- **Learning objectives.** Connect decisions and operational evidence to interview questions.
- **Prerequisites.** DEV-063.
- **Acceptance criteria.** Complete a walkthrough and demonstrate troubleshooting from evidence.
- **Troubleshooting exercise.** Explain a failure and recovery without relying on prepared notes.
- **Documentation.** [Official reference](https://docs.github.com/en/repositories).

## DEV-062 demonstration protocol

1. Generate synthetic monitoring jobs with k6 or Locust at a low initial rate.
2. Observe the application accepting jobs and record the tested rate.
3. Observe RabbitMQ queue depth increasing.
4. Observe KEDA requesting additional worker pods.
5. Observe Kubernetes scheduling pods on available capacity.
6. Capture unschedulable pod events when capacity is exhausted.
7. Observe Karpenter provisioning EC2 nodes.
8. Observe new workers processing the backlog.
9. Correlate metrics, logs and traces in Grafana.
10. Introduce a controlled application failure.
11. Investigate and identify the root cause from evidence.
12. Implement a correction.
13. Deploy the correction through GitHub Actions and Argo CD.
14. Verify recovery using the original failure signal.
15. Observe worker and node scale-down.
16. Verify AWS resource cleanup and costs.

Increase workload gradually within approved limits. Record rates, durations and measurements with the workload configuration. Claim only results supported by measurements.
