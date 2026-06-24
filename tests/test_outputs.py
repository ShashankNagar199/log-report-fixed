import json
from pathlib import Path


REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json not found"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Success criterion 1: total_requests equals the number of log entries."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: unique_ips equals the number of distinct client IPs."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: top_path equals the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_valid_json_report():
    """Success criterion 4: report is valid JSON at /app/report.json."""
    report = load_report()
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }