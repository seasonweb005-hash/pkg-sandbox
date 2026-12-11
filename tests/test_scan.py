from pathlib import Path
from scan import scan

FIXTURES = Path(__file__).parent / "fixtures"


def alerts(name):
    return [f for f in scan(FIXTURES / name) if f[0] != "process"]


def test_malicious_package_is_flagged():
    kinds = {kind for kind, _ in alerts("malicious.log")}
    assert "secret file" in kinds
    assert "odd connection" in kinds


def test_clean_package_has_no_alerts():
    assert alerts("clean.log") == []
