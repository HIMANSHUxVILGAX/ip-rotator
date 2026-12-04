import json
import os


def load_config(path="config.example.json"):
    # load json config or fallback to defaults
    defaults = {
        "socks_host": "127.0.0.1",
        "socks_port": 9050,
        "control_port": 9051,
        "control_password": "",
        "interval_sec": 30,
        "max_retries": 3,
        "cooldown_sec": 5,
        "ip_check_url": "https://api.ipify.org?format=json"
    }

    if not os.path.exists(path):
        print("config file not found, using defaults")
        return defaults

    with open(path, "r") as f:
        data = json.load(f)

    # merge with defaults in case something is missing
    for k in defaults:
        if k not in data:
            data[k] = defaults[k]

    # basic check for interval & ports
    if data["interval_sec"] < 10:
        print("interval too low, setting to 10s")
        data["interval_sec"] = 10

    if not (1 <= data["socks_port"] <= 65535) or not (1 <= data["control_port"] <= 65535):
        raise ValueError("invalid port number in config")

    return data
