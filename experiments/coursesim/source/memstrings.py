"""Prints readable strings (6 characters or more) from the memory of one running process.
Usage: sudo python3 memstrings.py PID. Reads only; the process continues."""
import re, sys
pid = sys.argv[1]
with open(f"/proc/{pid}/maps") as m, open(f"/proc/{pid}/mem", "rb", 0) as mem:
    for line in m:
        rng, perm, *_, = line.split(); name = line.split(None, 5)[5].strip() if len(line.split()) > 5 else ""
        if "r" not in perm or name in ("[vvar]", "[vsyscall]", "[vvar_vclock]") or ".so" in name: continue
        a, b = (int(x, 16) for x in rng.split("-")); mem.seek(a)
        try: data = mem.read(b - a)
        except OSError: continue
        for s in re.finditer(rb"[\x20-\x7e]{6,}", data):
            print(f"{a + s.start():#014x} {perm} {name or '(anonymous)':24} {s[0].decode()}")
