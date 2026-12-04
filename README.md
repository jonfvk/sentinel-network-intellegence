# Sentinel Network Intelligence

Sentinel is a DevOps and SRE apprenticeship project for a distributed endpoint availability monitoring service. An operator will register endpoints, identify whether failures originate in DNS, TCP, TLS or HTTP, and inspect historical results and incidents from multiple locations.

The repository contains the initial scaffold and curriculum. DEV-001 is in progress. The standalone DNS probe is available. Infrastructure and later probes are pending.

## Local setup

For DEV-001, use Python 3.11 or newer and run these commands yourself from the repository root. The first probe uses the standard library.

```sh
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -c 'import sys; print(sys.executable)'
```

Run the DNS probe from the repository root after activating the environment:

```sh
python src/sentinel/probes/dns.py github.com
python src/sentinel/probes/dns.py sentinel-hour-one.invalid.
```

The first command should return addresses with `success: true` when the local resolver can resolve GitHub. The second uses an absolute `.invalid` name and should return `success: false`, an empty address list and an error. Both commands print JSON with elapsed milliseconds and a UTC timestamp. `localhost` is a useful local success check if public DNS is unavailable.

Use `pyproject.toml` for project metadata and future tool configuration. Use `requirements.txt` as the pip dependency list and add pinned dependencies when the active ticket needs them.

## Repository layout

- `src/sentinel/` holds the planned application entry point and probe modules.
- `tests/` holds test scaffolding.
- `docs/` holds project memory and operational evidence.
- `.github/workflows/` is reserved for the CI/CD phase.

Planned paths include `docker/` for container assets, `infra/terraform/` for IaC, `deploy/kubernetes/` for Kubernetes resources, `deploy/helm/` for charts, `deploy/gitops/` for declarative environment state, `observability/` for telemetry configurations and `load-tests/` for synthetic load scenarios. Create each path as its ticket becomes active.

## Resume the apprenticeship

Start with [AGENTS.md](AGENTS.md), [project state](docs/PROJECT_STATE.md) and the [session handoff](docs/SESSION_HANDOFF.md), then open the active ticket in the [roadmap](docs/ROADMAP.md).

- [Requirements](docs/REQUIREMENTS.md) and [architecture](docs/ARCHITECTURE.md)
- [Engineering journal](docs/ENGINEERING_JOURNAL.md) and [skill matrix](docs/SKILL_MATRIX.md)
- [Cost register](docs/COST_REGISTER.md), [architecture decisions](docs/adr/), [runbooks](docs/runbooks/) and [incident reports](docs/incidents/)
