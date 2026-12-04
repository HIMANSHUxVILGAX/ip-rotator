import socket
import time


def check_control_port(host="127.0.0.1", port=9051):
    # quick tcp check to see if tor control port is open
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        sock.connect((host, port))
        sock.close()
        return True
    except Exception as e:
        print("cant connect to tor control port:", e)
        return False


def rotate_ip(host="127.0.0.1", port=9051, password="", cooldown=5):
    # todo: send AUTHENTICATE and SIGNAL NEWNYM over socket
    # placeholder for phase 2
    print(f"[todo] would send SIGNAL NEWNYM to {host}:{port} and wait {cooldown}s")
    time.sleep(1)
    return False
