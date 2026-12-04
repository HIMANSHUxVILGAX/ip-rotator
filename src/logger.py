from datetime import datetime

def print_status(cycle, old_ip, new_ip, ms):
    t = datetime.now().strftime("%H:%M:%S")
    print(f"#{cycle} | {t} | {old_ip} -> {new_ip} | {ms}ms")
