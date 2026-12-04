import time

# todo: wire up main rotation loop + ctrl+c (SIGINT) handler


def start_loop(cfg):
    # basic placeholder for timer loop
    # will use time.monotonic() so sleep doesnt drift
    print(f"[todo] scheduler will run every {cfg['interval_sec']}s")
    pass
