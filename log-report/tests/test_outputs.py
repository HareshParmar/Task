import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_findings_saved():
    """Verifies: 'Save your findings so they can be reviewed.'"""
    assert REPORT_PATH.exists(), "report.json does not exist"
    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json content is not a JSON object"


def test_requests_count():
    """Verifies: 'how many requests there were'"""
    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Expected 6 requests, got {data.get('total_requests')}"


def test_clients_involved():
    """Verifies: 'the clients involved'"""
    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"


def test_popular_pages():
    """Verifies: 'which pages were popular'"""
    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"Expected top path '/index.html', got {data.get('top_path')}"
