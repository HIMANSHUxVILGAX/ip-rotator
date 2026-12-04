import os
import sys

# quick fix so running "python src/main.py" from root finds sibling files
sys.path.insert(0, os.path.dirname(__file__))

from config import load_config
from rotator import check_control_port
from verifier import get_current_ip


def main():
    print("--- IP Rotator (early WIP) ---")
    cfg = load_config("config.example.json")
    print(f"loaded config: interval={cfg['interval_sec']}s, socks={cfg['socks_port']}, ctrl={cfg['control_port']}")

    # check if tor control port is reachable
    ctrl_ok = check_control_port(cfg["socks_host"], cfg["control_port"])
    if not ctrl_ok:
        print("tor does not seem to be running on control port yet")
        # todo: exit cleanly here later once tor service is setup

    # try checking current ip via socks5h
    ip, lat = get_current_ip(cfg["socks_host"], cfg["socks_port"], cfg["ip_check_url"])
    if ip:
        print(f"current tor ip: {ip} ({lat} ms)")
    else:
        print("could not fetch ip (make sure tor + pysocks are ready)")

    # todo: start scheduler loop with guard + logger
    print("phase 1 check done. rotation loop todo next.")


if __name__ == "__main__":
    main()
