import time
import requests

def fetch_ip(host='127.0.0.1', port=9050, url='https://api.ipify.org?format=json'):
    proxy = f"socks5h://{host}:{port}"
    proxies = {"http": proxy, "https": proxy}

    t1 = time.time()
    try:
        r = requests.get(url, proxies=proxies, timeout=10)
        ms = int((time.time() - t1) * 1000)
        ip = r.json().get("ip")
        return ip, ms
    except Exception as err:
        print("error getting ip:", err)
        return None, 0
