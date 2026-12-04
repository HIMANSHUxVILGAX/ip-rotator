import os, sys
sys.path.insert(0, os.path.dirname(__file__))

from config import load_config
from rotator import is_tor_ctrl_open
from verifier import fetch_ip

def main():
    cfg = load_config("config.example.json")
    print("Config:", cfg["interval_sec"], cfg["socks_port"], cfg["control_port"])

    if is_tor_ctrl_open(cfg["socks_host"], cfg["control_port"]):
        print("Tor control port OK")
    else:
        print("Tor control port not open")

    ip, ms = fetch_ip(cfg["socks_host"], cfg["socks_port"], cfg["ip_url"])
    if ip:
        print("Current IP:", ip, f"({ms}ms)")
    else:
        print("IP check failed")

if __name__ == "__main__":
    main()
