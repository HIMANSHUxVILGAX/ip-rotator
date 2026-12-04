import time
import requests


def get_current_ip(socks_host="127.0.0.1", socks_port=9050, url="https://api.ipify.org?format=json"):
    # always use socks5h so dns goes through tor too
    proxy_url = f"socks5h://{socks_host}:{socks_port}"
    proxies = {
        "http": proxy_url,
        "https": proxy_url
    }

    start = time.time()
    try:
        res = requests.get(url, proxies=proxies, timeout=10)
        latency_ms = round((time.time() - start) * 1000, 1)
        data = res.json()
        return data.get("ip"), latency_ms
    except Exception as e:
        print("ip check failed:", e)
        return None, None
