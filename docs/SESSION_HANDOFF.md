# Session handoff

## 2026-12-04 — DEV-001 DNS reference implementation

The apprentice asked Codex to implement and explain this simple probe and to teach larger work component by component. Codex wrote `src/sentinel/probes/dns.py` and updated `AGENTS.md`, `README.md`, architecture, requirements, roadmap, state, journal and this handoff. Learner understanding is pending. The apprentice reported that the earlier instructions lacked a clear editing location and concrete verification commands.

The project was transferred to the clone of `jonfvk/sentinel-network-intellegence` on `main`. The original checkout had a Python 3.10.5 virtual environment. Create a fresh local environment in this checkout using Python 3.11 or newer, as declared in the project metadata. No installs or AWS changes were made.

Codex ran the probe with `localhost`, `github.com` and `sentinel-hour-one.invalid.`. Localhost succeeded. Both public-name attempts returned structured resolver errors, as expected for the absolute .invalid name. An inline mocked check verified IPv4/IPv6 extraction and deduplication, failure shape, duration, UTC and JSON round-tripping. Public success and verification on Python 3.11 or newer remain open.

## Exact next assignment

From the Sentinel repository root, read `src/sentinel/probes/dns.py` and run:

```sh
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python --version
python src/sentinel/probes/dns.py github.com
python src/sentinel/probes/dns.py sentinel-hour-one.invalid.
```

Share both outputs. Explain what `getaddrinfo()` measures, why duration is captured on error and why a second lookup could be faster. Use `python src/sentinel/probes/dns.py localhost` to check local resolution if GitHub fails. Keep DEV-001 open until the acceptance evidence has been reviewed.
