import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from config import load_config
from guard import is_duplicate_ip, record_ip


def test_default_config():
    cfg = load_config("nonexistent_file.json")
    assert cfg["socks_port"] == 9050
    assert cfg["control_port"] == 9051
    assert cfg["interval_sec"] >= 10
    print("test_default_config passed")


def test_guard_basic():
    record_ip("1.2.3.4")
    assert is_duplicate_ip("1.2.3.4") is True
    assert is_duplicate_ip("5.6.7.8") is False
    print("test_guard_basic passed")


if __name__ == "__main__":
    test_default_config()
    test_guard_basic()
    # todo: add tests for verifier and retry backoff later
