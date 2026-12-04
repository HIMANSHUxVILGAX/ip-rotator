import json
import os
import random
import sys
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, os.path.dirname(__file__))

from config import load_config
from guard import add_ip, check_duplicate, seen_ips
from rotator import is_tor_ctrl_open
from verifier import fetch_ip

history = []

HTML_PAGE = """<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>IP Rotator - Test Dashboard</title>
  <style>
    body { font-family: Arial, sans-serif; background: #11161d; color: #e6edf3; margin: 0; padding: 24px; }
    .wrap { max-width: 820px; margin: 0 auto; }
    h2 { margin-top: 0; }
    .row { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 16px; }
    .card { background: #1b222c; border: 1px solid #2d3748; border-radius: 8px; padding: 14px; flex: 1; min-width: 200px; }
    .label { font-size: 12px; color: #8b949e; margin-bottom: 6px; }
    .val { font-size: 18px; font-weight: bold; }
    .ok { color: #3fb950; }
    .bad { color: #f85149; }
    button { background: #238636; color: #fff; border: none; padding: 9px 14px; border-radius: 6px; cursor: pointer; margin-right: 8px; }
    button.sec { background: #30363d; }
    button:hover { opacity: 0.9; }
    table { width: 100%; border-collapse: collapse; margin-top: 12px; background: #1b222c; border-radius: 8px; overflow: hidden; }
    th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid #2d3748; font-size: 14px; }
    th { color: #8b949e; font-weight: normal; }
  </style>
</head>
<body>
  <div class="wrap">
    <h2>IP Rotator - Testing Dashboard</h2>

    <div class="row">
      <div class="card">
        <div class="label">ControlPort (9051)</div>
        <div class="val" id="ctrl">Not checked</div>
      </div>
      <div class="card">
        <div class="label">Current Tor IP</div>
        <div class="val" id="curIp">-</div>
      </div>
      <div class="card">
        <div class="label">Interval / Retries</div>
        <div class="val" id="cfgInfo">-</div>
      </div>
    </div>

    <div style="margin-bottom: 16px;">
      <button onclick="runLiveCheck()">Run Live Check</button>
      <button class="sec" onclick="runSim()">Simulate Test Cycle</button>
      <button class="sec" onclick="clearData()">Clear</button>
    </div>

    <div class="card" style="margin-bottom: 16px;">
      <div class="label">Recent IP History (Guard Window)</div>
      <div id="seenList" style="font-family: monospace;">[]</div>
    </div>

    <table>
      <thead>
        <tr><th>#</th><th>Time</th><th>IP</th><th>Latency</th><th>Status</th></tr>
      </thead>
      <tbody id="logBody">
        <tr><td colspan="5" style="color:#8b949e;">No checks run yet</td></tr>
      </tbody>
    </table>
  </div>

  <script>
    function render(data) {
      var ctrl = document.getElementById("ctrl");
      ctrl.textContent = data.ctrl_open ? "Connected" : "Offline";
      ctrl.className = "val " + (data.ctrl_open ? "ok" : "bad");

      document.getElementById("curIp").textContent = data.ip ? data.ip + " (" + data.ms + "ms)" : "Unavailable";
      document.getElementById("cfgInfo").textContent = data.config.interval_sec + "s / " + data.config.max_retries;
      document.getElementById("seenList").textContent = JSON.stringify(data.seen_ips);

      var body = document.getElementById("logBody");
      if (!data.history.length) {
        body.innerHTML = '<tr><td colspan="5" style="color:#8b949e;">No checks run yet</td></tr>';
        return;
      }
      body.innerHTML = data.history.slice().reverse().map(function(row) {
        return "<tr><td>" + row.cycle + "</td><td>" + row.time + "</td><td>" + row.ip + "</td><td>" + row.ms + "ms</td><td>" + row.status + "</td></tr>";
      }).join("");
    }

    async function runLiveCheck() {
      var res = await fetch("/api/check");
      render(await res.json());
    }

    async function runSim() {
      var res = await fetch("/api/sim", { method: "POST" });
      render(await res.json());
    }

    async function clearData() {
      var res = await fetch("/api/clear", { method: "POST" });
      render(await res.json());
    }

    runLiveCheck();
  </script>
</body>
</html>
"""


def get_snapshot(ctrl_open=False, ip=None, ms=0):
    cfg = load_config("config.example.json")
    return {
        "config": cfg,
        "ctrl_open": ctrl_open,
        "ip": ip,
        "ms": ms,
        "seen_ips": list(seen_ips),
        "history": list(history)
    }


class DashboardHandler(BaseHTTPRequestHandler):
    def send_json(self, payload, code=200):
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/":
            raw = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        if self.path == "/api/check":
            cfg = load_config("config.example.json")
            ctrl_ok = is_tor_ctrl_open(cfg["socks_host"], cfg["control_port"])
            ip, ms = fetch_ip(cfg["socks_host"], cfg["socks_port"], cfg["ip_url"])
            now = datetime.now().strftime("%H:%M:%S")
            if ip:
                dup = check_duplicate(ip)
                add_ip(ip)
                status = "Duplicate IP" if dup else "OK (Live)"
            else:
                status = "Tor offline / no PySocks"
            history.append({
                "cycle": len(history) + 1,
                "time": now,
                "ip": ip or "-",
                "ms": ms,
                "status": status
            })
            self.send_json(get_snapshot(ctrl_ok, ip, ms))
            return

        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        if self.path == "/api/sim":
            cfg = load_config("config.example.json")
            fake_ip = f"185.220.101.{random.choice([12, 34, 56, 78, 91])}"
            ms = random.randint(180, 620)
            dup = check_duplicate(fake_ip)
            if not dup:
                add_ip(fake_ip)
            status = "Collision detected (sim)" if dup else "Rotated (sim)"
            history.append({
                "cycle": len(history) + 1,
                "time": datetime.now().strftime("%H:%M:%S"),
                "ip": fake_ip,
                "ms": ms,
                "status": status
            })
            self.send_json(get_snapshot(False, fake_ip, ms))
            return

        if self.path == "/api/clear":
            seen_ips.clear()
            history.clear()
            self.send_json(get_snapshot())
            return

        self.send_response(404)
        self.end_headers()

    def log_message(self, format, *args):
        return


def main():
    port = 8080
    server = HTTPServer(("127.0.0.1", port), DashboardHandler)
    print(f"Test dashboard running at http://127.0.0.1:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped")
        server.server_close()


if __name__ == "__main__":
    main()
