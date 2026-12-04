# Automated IP Rotation System (WIP)

Python + Tor SOCKS5/ControlPort tool to rotate public IP on a timer.

## Setup (in progress)
1. Install Tor Expert Bundle (make sure `tor.exe` is running with ControlPort 9051 and SocksPort 9050)
2. Install libs:
   ```
   pip install -r requirements.txt
   ```
3. Run:
   ```
   python src/main.py
   ```

## Status
- [x] Folder structure & config loader
- [x] Basic IP check over socks5h + ControlPort socket test
- [ ] NEWNYM signal + cooldown (working on it)
- [ ] Scheduler loop + Ctrl+C summary
- [ ] IP collision guard & log file saving
