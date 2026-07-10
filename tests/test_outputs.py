from pathlib import Path
import json


def load_report():
    """Helper function to load the generated report."""
    with open("/app/report.json") as f:
        return json.load(f)


def test_report_exists():
    """Success Criterion 1: The report is written to /app/report.json with the required JSON schema."""
    assert Path("/app/report.json").exists(), "report.json was not created"

    report = load_report()
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }, f"Unexpected report schema: {set(report.keys())}"


def test_total_requests():
    """Success Criterion 2: Report contains the correct total request count."""
    report = load_report()
    assert report["total_requests"] == 6, \
        f"Expected total_requests=6, got {report['total_requests']}"


def test_unique_ips():
    """Success Criterion 3: Report contains the correct number of unique IPs."""
    report = load_report()
    assert report["unique_ips"] == 3, \
        f"Expected unique_ips=3, got {report['unique_ips']}"


def test_top_path():
    """Success Criterion 4: Report contains the most requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html", \
        f"Expected top_path='/index.html', got {report['top_path']}"
