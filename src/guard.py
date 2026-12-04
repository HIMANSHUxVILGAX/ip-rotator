# todo: keep recent IP list (sliding window) to catch duplicate exit IPs

recent_ips = []


def is_duplicate_ip(new_ip):
    # basic check against recent ips
    if new_ip in recent_ips:
        return True
    return False


def record_ip(ip, max_history=5):
    # todo: add backoff retry helper here later
    if ip:
        recent_ips.append(ip)
        if len(recent_ips) > max_history:
            recent_ips.pop(0)
