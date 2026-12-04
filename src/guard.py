seen_ips = []

def check_duplicate(ip):
    return ip in seen_ips

def add_ip(ip):
    if ip:
        seen_ips.append(ip)
        if len(seen_ips) > 5:
            seen_ips.pop(0)
