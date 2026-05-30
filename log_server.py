#!/usr/bin/env python3
from http.server import HTTPServer, BaseHTTPRequestHandler
import signal
import sys

HOST = "0.0.0.0"
PORT = 8080


class LogHandler(BaseHTTPRequestHandler):

    def log_message(self, format, *args):
        return

    def do_POST(self):
        try:
            length = int(self.headers.get('Content-Length', 0))
            data = self.rfile.read(length).decode('utf-8', errors='ignore')

            print(data, flush=True)

            self.send_response(200)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()

        except Exception as e:
            print(f"[ERROR] {e}", flush=True)
            self.send_response(500)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()


def shutdown_handler(sig, frame):
    print("\n[LOG SERVER] Shutting down...")
    sys.exit(0)


if __name__ == "__main__":
    # Linux-safe Ctrl+C handling
    signal.signal(signal.SIGINT, shutdown_handler)

    print(f"[LOG SERVER] Listening on {HOST}:{PORT}")
    print("[LOG SERVER] Ready for incoming logs...")

    HTTPServer((HOST, PORT), LogHandler).serve_forever()