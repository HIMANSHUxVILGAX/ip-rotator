from datetime import datetime

# todo: save logs into logs/ folder and print exit summary at the end


def log_cycle(cycle_num, old_ip, new_ip, latency_ms):
    now = datetime.now().strftime("%H:%M:%S")
    print(f"Cycle {cycle_num} | {now} | {old_ip} -> {new_ip} | {latency_ms} ms")
