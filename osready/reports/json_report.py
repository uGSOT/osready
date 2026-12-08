"""
reports/json_report.py
----------------------
Formats check results and the readiness score as JSON so CI scripts or
editor tools can parse osready output reliably without scraping terminal text.
"""

from dataclasses import asdict
import json

from osready.reports.scorer import calculate_score, has_blocking_failure


def print_json_report(results) -> None:
    """Print check results and summary score as structured JSON."""
    payload = {
        "score": calculate_score(results),
        "blocking_failure": has_blocking_failure(results),
        "results": [asdict(result) for result in results],
    }
    print(json.dumps(payload, indent=2))
