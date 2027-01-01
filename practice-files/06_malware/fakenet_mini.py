"""A tiny simulated network for the CourseSim labs. Listens on 127.0.0.1 only.
UDP 5353 answers every DNS question with 127.0.0.1. TCP 8080 answers every web request.
Every event is written with UTC time to fakenet_log.csv. Stop with Ctrl+C."""
import csv, socket, threading, time
from datetime import datetime, timezone
out = open("fakenet_log.csv", "w", newline=""); w = csv.writer(out)
w.writerow(["utc", "service", "client_port", "request"]); lock = threading.Lock()
def note(*r):
    with lock:
        w.writerow([datetime.now(timezone.utc).isoformat(timespec="milliseconds"), *r]); out.flush()
def dns():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.bind(("127.0.0.1", 5353))
    while True:
        q, a = s.recvfrom(512); n, i = [], 12
        while q[i]: n.append(q[i+1:i+1+q[i]].decode("ascii", "replace")); i += q[i] + 1
        note("dns", a[1], ".".join(n))
        s.sendto(q[:2] + b"\x81\x80\0\1\0\1\0\0\0\0" + q[12:i+5] + b"\xc0\x0c\0\1\0\1\0\0\0\x3c\0\4\x7f\0\0\1", a)
def web():
    s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("127.0.0.1", 8080)); s.listen(8)
    while True:
        c, a = s.accept(); r = c.recv(2048).decode("ascii", "replace")
        note("http", a[1], r.split("\r\n")[0] + " | " + "; ".join(x for x in r.split("\r\n")[1:3]))
        c.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 4\r\nConnection: close\r\n\r\nwait"); c.close()
threading.Thread(target=dns, daemon=True).start(); threading.Thread(target=web, daemon=True).start()
print("Simulated network running on 127.0.0.1 (DNS 5353, web 8080). Ctrl+C stops it.")
try:
    while True: time.sleep(1)
except KeyboardInterrupt: pass
