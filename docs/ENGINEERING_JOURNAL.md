# Engineering journal

## 2026-12-03 — DEV-001 kickoff

- **Apprentice attempt and implementation.** The apprentice provided the project brief. No apprentice code, virtual environment or manual probe run has been evidenced.
- **Codex assistance.** Inspected the workspace, initialized Git in a dedicated project directory, created project memory, scaffolding and the roadmap, and assigned the DNS probe.
- **Commands used.** Workspace inspection used `ls -a`, `rg --files` and `git status --short`. Setup used `mkdir` and `git init -b main`. Verification used `git status --short --untracked-files=all`, `git log -1` and a shell audit of scaffold files and roadmap headings.
- **Problem and hypothesis.** The parent workspace returned “not a git repository.” The empty project was expected to need a dedicated Git root.
- **Cause and resolution.** The parent directory had no Git metadata. Sentinel was initialized in its own subdirectory.
- **Observed results.** Scaffold and roadmap checks passed. No application tests or DNS probe runs were performed.
- **Lesson to demonstrate.** OS-resolver elapsed time and direct DNS server latency are different measurements.
- **Open questions.** Which output fields and error boundaries will the apprentice choose? How will they interpret repeated timing observations?

## 2026-12-04 — DEV-001 DNS reference implementation

- **Apprentice attempt and implementation.** The apprentice requested an implemented example and exact terminal commands. A virtual environment existed at inspection. Its creation commands and any apprentice probe runs were not observed.
- **Codex assistance.** Implemented the DNS function and single-host command entry point. Updated the learning instructions and project memory.
- **Commands and evidence.** Used `.venv/bin/python --version`, then ran `.venv/bin/python src/sentinel/probes/dns.py` with `localhost`, `github.com` and `sentinel-hour-one.invalid.`. An inline check with `PYTHONPATH=src .venv/bin/python -` used mocked getaddrinfo outcomes and checked address deduplication, elapsed duration, UTC and JSON.
- **Problems and hypotheses.** The existing environment used Python 3.10.5. The live GitHub lookup returned resolver error 8. A localhost success and mocked checks confirmed the main execution paths. The upstream reason for the GitHub lookup failure is unverified.
- **Resolution.** Local success and graceful failure were verified. Public success and runtime compatibility with the declared minimum remain pending.
- **Lesson to demonstrate.** Explain what the OS resolver can include in its measurement and why timing and UTC timestamps use different clocks.
- **Remaining questions.** Does GitHub resolve from the apprentice’s regular terminal, and which Python interpreter will be used for later tickets?

## 2026-12-04 — DEV-001 apprentice smoke checks

- **Apprentice attempt.** Ran `python src/sentinel/probes/dns.py github.com` and `python src/sentinel/probes/dns.py sentinel-hour-one.invalid.` from the new clone using the active environment. No apprentice code change was reported.
- **Observed outputs.** GitHub returned `140.82.114.4`, success and a UTC timestamp in 76.115 ms. The absolute .invalid name returned failure, an empty address list and resolver error 8 in 3.094 ms.
- **Codex assistance.** Reviewed the supplied results and updated the project state and handoff. No additional probe tests were run.
- **Resolution and remaining questions.** Both live result paths were demonstrated. Explain OS resolver behavior, caching and timing before starting DEV-002. The reported Python 3.10.5 environment remains below the project metadata minimum.
