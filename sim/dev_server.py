#!/usr/bin/env python3
"""iPad 確認用のサーバー（試作専用・公開しない）。
このフォルダを配信しつつ、デバッグモードの記録を保存する。
  debug-log/日付.jsonl     … 1問1行の記録（数字）
  debug-log/img/日付_No.png … その問題の結果画像（番号と点数入り）
使い方：python3 ~/code/rippoutai-kiwamatter/sim/dev_server.py  → iPad で http://MacBook-Air-61.local:8000
"""
import base64, datetime, glob, http.server, json, os, threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "debug-log")
IMG = os.path.join(LOG, "img")
LOCK = threading.Lock()

def next_no():
    """通し番号（日をまたいでも続く）"""
    nos = [int(os.path.basename(p).split("_No")[1].split(".")[0]) for p in glob.glob(os.path.join(IMG, "*_No*.png"))]
    return max(nos, default=0) + 1

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")  # 再読み込みで必ず最新版を開く
        super().end_headers()

    def do_POST(self):
        if self.path != "/log":
            self.send_error(404); return
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            rec = json.loads(body)
        except ValueError:
            self.send_error(400); return
        today = datetime.date.today().isoformat()
        with LOCK:
            os.makedirs(IMG, exist_ok=True)
            no = next_no()
            rec["no"] = no
            img = rec.pop("img", "")
            if img.startswith("data:image/png;base64,"):
                name = "%s_No%03d.png" % (today, no)
                with open(os.path.join(IMG, name), "wb") as f:
                    f.write(base64.b64decode(img.split(",", 1)[1]))
                rec["img"] = "img/" + name
            with open(os.path.join(LOG, today + ".jsonl"), "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        out = json.dumps({"no": no}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers(); self.wfile.write(out)

    def log_message(self, fmt, *args):
        pass  # ターミナルを静かに

if __name__ == "__main__":
    print("配信中：http://MacBook-Air-61.local:8000  （止めるときは Ctrl+C）")
    print("記録の保存先：" + LOG)
    try:
        http.server.ThreadingHTTPServer(("", 8000), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\n止めました")
