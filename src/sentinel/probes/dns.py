"""Measure application-observed hostname resolution."""

import argparse
import json
import socket
from datetime import datetime, timezone
from time import perf_counter


def probe_dns(hostname: str) -> dict[str, str | float | bool | list[str] | None]:
    """Resolve a hostname through the OS and return a JSON-ready observation."""
    addresses: list[str] = []
    error = None

    started = perf_counter()
    try:
        candidates = socket.getaddrinfo(
            hostname, None, family=socket.AF_UNSPEC, type=socket.SOCK_STREAM
        )
    except socket.gaierror as exc:
        elapsed_ms = (perf_counter() - started) * 1_000
        error = str(exc)
    else:
        elapsed_ms = (perf_counter() - started) * 1_000
        addresses = list(dict.fromkeys(candidate[4][0] for candidate in candidates))

    return {
        "hostname": hostname,
        "success": error is None,
        "addresses": addresses,
        "elapsed_ms": elapsed_ms,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "error": error,
    }


def main() -> None:
    """Print a single DNS observation for a terminal smoke check."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hostname", help="Hostname to resolve, such as github.com")
    args = parser.parse_args()
    print(json.dumps(probe_dns(args.hostname), indent=2))


if __name__ == "__main__":
    main()
