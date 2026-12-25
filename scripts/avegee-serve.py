#!/usr/bin/env python3
"""เปิดเกม AVEGEE ให้คุณเป้ตรวจ: python3 scripts/avegee-serve.py <โฟลเดอร์ worktree> [พอร์ต 8942]
ต่างจาก `python3 -m http.server`: คิวรับการเชื่อมต่อ 128 (ของเดิม 5 — เกมโหลดหลายร้อยไฟล์พร้อมกันแล้วโดนตัด ECONNRESET, เจอ 25 ธ.ค. 2569)
และสั่งเบราว์เซอร์ถามไฟล์ใหม่ทุกครั้ง (no-cache) จึงไม่ค้างของเก่าหลังอัปเดตงาน"""
import functools, http.server, sys

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()
    def log_message(self, *a): pass

class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128

root, port = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 8942
Server(('127.0.0.1', port), functools.partial(Handler, directory=root)).serve_forever()
