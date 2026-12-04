import json
import os

DEFAULT_CFG = {
    "socks_host": "127.0.0.1",
    "socks_port": 9050,
    "control_port": 9051,
    "interval_sec": 30,
    "max_retries": 3,
    "ip_url": "https://api.ipify.org?format=json"
}

def load_config(file_path="config.example.json"):
    if not os.path.exists(file_path):
        return DEFAULT_CFG.copy()

    f = open(file_path, "r")
    cfg = json.load(f)
    f.close()

    if cfg.get("interval_sec", 30) < 10:
        cfg["interval_sec"] = 10

    if cfg.get("socks_port", 9050) <= 0 or cfg.get("control_port", 9051) <= 0:
        print("invalid port in config")

    return cfg
