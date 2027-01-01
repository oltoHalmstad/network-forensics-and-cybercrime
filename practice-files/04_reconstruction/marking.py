"""Random packet marking for Lab 4.2: how many packets until every router's mark has arrived?
Usage: python3 marking.py ROUTERS PROBABILITY"""
import random, statistics, sys
d, p = int(sys.argv[1]), float(sys.argv[2]); random.seed(8005)
def run():
    seen, n = set(), 0
    while len(seen) < d:
        n += 1; mark = None
        for r in range(d):              # router 0 is farthest from the victim
            if random.random() < p: mark = r
        if mark is not None: seen.add(mark)
    return n
r = [run() for _ in range(500)]
print(f"{d} routers, p = {p}: median {statistics.median(r):.0f} packets, 90% of runs below {sorted(r)[450]}")
