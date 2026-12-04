import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from config import load_config
from guard import check_duplicate, add_ip

cfg = load_config("missing.json")
assert cfg["socks_port"] == 9050
assert cfg["interval_sec"] >= 10

add_ip("10.0.0.1")
assert check_duplicate("10.0.0.1") == True
assert check_duplicate("10.0.0.2") == False

print("tests passed")
