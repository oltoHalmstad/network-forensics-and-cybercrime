"""Size, SHA-256, entropy and readable strings of files. Usage: python3 filestats.py FILE ..."""
import hashlib, math, re, sys
from collections import Counter
def H(b):
    n = len(b); return sum(-c / n * math.log2(c / n) for c in Counter(b).values()) if n else 0.0
print(f"{'file':28}{'bytes':>9}{'entropy':>9}{'strings':>9}  sha256")
for p in sys.argv[1:]:
    b = open(p, "rb").read()
    print(f"{p.split('/')[-1]:28}{len(b):>9}{H(b):>9.2f}{len(re.findall(rb'[ -~]{6,}', b)):>9}  {hashlib.sha256(b).hexdigest()}")
