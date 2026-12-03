"""Máy chủ demo chỉ nghe ở máy này (127.0.0.1). Trang gọi /dau-ra thì chạy thật các script."""
import json, os, subprocess, sys, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DEMO = Path(__file__).resolve().parent
R = DEMO.parent
PORT = 8795
CSV = ["du-lieu/chuyen_di_tuan48.csv", "--thanh-toan", "du-lieu/thanh_toan_tuan48.csv", "--ngay-trich", "2026-11-30 06:00"]
RUNS = [
    ("1 · Pipeline gốc", ["scripts/chay_pipeline.py"]),
    ("2 · Quy tắc chất lượng — số dòng vi phạm", ["-m", "labkit", "--chay-luat"]),
    ("3 · Hồ sơ sáu chiều (profile.py)", ["capstone/skills/caseco-dq-profile/scripts/profile.py", *CSV]),
]

def run_all():
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    python = sys.executable.replace("pythonw.exe", "python.exe")
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    out = []
    for title, args in RUNS:
        r = subprocess.run([python, *args], cwd=R, env=env, capture_output=True, text=True,
                           encoding="utf-8", timeout=60, creationflags=flags)
        cmd = "python " + " ".join(f'"{a}"' if " " in a else a for a in args)
        out.append({"title": title, "cmd": cmd, "ok": r.returncode == 0,
                    "text": (r.stdout + r.stderr).rstrip().lstrip("\n")})
    return out

class Handler(BaseHTTPRequestHandler):
    def send(self, body, kind="text/html; charset=utf-8", code=200):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def local(self):
        return self.headers.get("Host", "").split(":")[0] in ("localhost", "127.0.0.1")

    def do_GET(self):
        path = self.path.split("?")[0]
        if not self.local():
            self.send(b"forbidden", code=403)
        elif path in ("/", "/demo.html"):
            self.send((DEMO / "demo.html").read_bytes())
        elif path == "/dau-ra":
            self.send(json.dumps(run_all(), ensure_ascii=False).encode(), "application/json; charset=utf-8")
        else:
            self.send(b"not found", code=404)

    def do_POST(self):
        if self.local() and self.path == "/tat" and self.headers.get("X-Demo") == "tat":
            self.send(b"ok")
            threading.Thread(target=self.server.shutdown).start()
        else:
            self.send(b"not found", code=404)

    def log_message(self, *args):  # chạy bằng pythonw không có cửa sổ để ghi log
        pass

class Server(ThreadingHTTPServer):
    allow_reuse_address = False  # để lần bật thứ hai báo cổng đang dùng

if __name__ == "__main__":
    Server(("127.0.0.1", PORT), Handler).serve_forever()
