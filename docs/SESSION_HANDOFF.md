# Session handoff

## 2026-12-04 — DEV-001 DNS reference implementation

The apprentice asked Codex to implement and explain this simple probe and to teach larger work component by component. Codex wrote `src/sentinel/probes/dns.py` and updated `AGENTS.md`, `README.md`, architecture, requirements, roadmap, state, journal and this handoff. Learner understanding is pending. The apprentice reported that the earlier instructions lacked a clear editing location and concrete verification commands.

GitHub was renamed to `jonfvk/sentinel-network-intelligence` and the clone’s origin was updated. The checkout folder is still `sentinel-network-intellegence`. The correctly spelled sibling is the original checkout. The apprentice ran the standalone probe with Python 3.10.5. Project metadata requires 3.11 or newer. No installs or AWS changes were made.

Codex ran the probe with `localhost`, `github.com` and `sentinel-hour-one.invalid.`. Localhost succeeded. Both public-name attempts returned structured resolver errors, as expected for the absolute .invalid name. An inline mocked check verified IPv4/IPv6 extraction and deduplication, failure shape, duration, UTC and JSON round-tripping. The apprentice then resolved github.com successfully in 76.115 ms and observed graceful failure for the absolute .invalid hostname in 3.094 ms. Verification on Python 3.11 or newer remains open.

## Exact next assignment

Read `src/sentinel/probes/dns.py`. Explain how Python uses the OS resolver, how caching could affect a second lookup, and why the failed attempt still reports an elapsed duration and UTC timestamp. After DEV-001 review, start the successful connection path in `src/sentinel/probes/tcp.py` using a local listener.
