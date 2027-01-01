"""Calculates the results in Chapter 6 again from the raw records.

Usage: python3 measure.py      (writes ../measurements/*.csv; standard library only)"""
import csv, glob, hashlib, math, os, re, statistics as st, struct
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
os.makedirs(root + "/measurements", exist_ok=True)
def syns(path):
    """Times of TCP SYN packets (without ACK) in a classic little-endian Ethernet pcap."""
    b = open(path, "rb").read(); i, r = 24, []
    while i + 16 <= len(b):
        s, u, n, _ = struct.unpack("<IIII", b[i:i+16]); f = b[i+16:i+16+n]; i += 16 + n
        if f[12:14] == b"\x08\x00" and f[23] == 6:
            tcp = f[14 + (f[14] & 15) * 4:]
            if tcp[13] & 0x12 == 0x02: r.append((s * 1_000_000 + u, struct.unpack(">H", tcp[:2])[0]))
    return r
def H(b): return sum(-c / len(b) * math.log2(c / len(b)) for c in Counter(b).values())
contacts, summary, static = [], [], []
for d in sorted(glob.glob(root + "/runs/*/*/")):
    run = "/".join(d.rstrip("/").split("/")[-2:]); t = syns(d + "lo.pcap")
    g = [(b[0] - a[0]) / 1e6 for a, b in zip(t, t[1:])]
    for k, (u, port) in enumerate(t, 1):
        contacts.append([run, k, f"{u // 1_000_000}.{u % 1_000_000:06d}", port, f"{g[k-2]:.6f}" if k > 1 else ""])
    files = re.findall(r'openat\(AT_FDCWD, "(sim_out/[^"]+)", O_WRONLY', open(d + "trace.txt").read())
    summary.append([run, len(t), f"{sum(g):.6f}" if g else "", f"{st.mean(g):.4f}" if g else "",
                    f"{st.stdev(g):.4f}" if g else "", f"{st.stdev(g)/st.mean(g):.4f}" if g else "", len(files), " ".join(files)])
    for p in glob.glob(d + "coursesim_v*"):
        b = open(p, "rb").read(); static.append([run, os.path.basename(p), len(b), f"{H(b):.2f}", hashlib.sha256(b).hexdigest()])
for name, head, rows in (
    ("contacts.csv", ["run", "contact", "syn_time_unix_utc", "client_port", "seconds_since_previous"], contacts),
    ("summary.csv", ["run", "contacts", "elapsed_s", "mean_s", "sample_sd_s", "cv", "files_created", "files"], summary),
    ("static.csv", ["run", "file", "bytes", "entropy_bits_per_byte", "sha256"], static)):
    with open(f"{root}/measurements/{name}", "w", newline="") as f: csv.writer(f).writerows([head] + rows)
for r in summary: print(*r, sep="  ")
