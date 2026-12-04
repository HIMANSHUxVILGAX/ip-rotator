import socket

def is_tor_ctrl_open(host="127.0.0.1", port=9051):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(3)
    try:
        s.connect((host, port))
        s.close()
        return True
    except Exception as e:
        print("tor control port error:", e)
        return False

def send_newnym():
    return False
