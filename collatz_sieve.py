#!/usr/bin/env python
"""COLLATZ HOT CORRIDOR SIEVE
DaShawn / Guinea Pig Trench LLC - June 2026"""
import json, time
from datetime import datetime
from pathlib import Path

OUTPUT = Path("./collatz_output.json")
CHUNK_SIZE = 10_000_000
HOT_MOD9 = {0, 3, 6}
SAVE_INTERVAL = 100_000
RUN_START = time.time()

print("=" * 60)
print("COLLATZ HOT CORRIDOR SIEVE")
print(f"Start: {datetime.now().isoformat()}")
print(f"Target: mod24=0, mod9 in {HOT_MOD9}")
print("=" * 60)

if OUTPUT.exists():
    state = json.loads(OUTPUT.read_text())
    start_n = state.get("last_n", 1)
    trajectories = state.get("trajectories", [])
    stats = state.get("stats", {"stable": 0, "breach": 0, "neutral": 0,
                                  "total_checked": 0, "max_stop": 0, "max_val": 0})
else:
    start_n = 1
    trajectories = []
    stats = {"stable": 0, "breach": 0, "neutral": 0,
             "total_checked": 0, "max_stop": 0, "max_val": 0}

chunk_base = stats["total_checked"]
last_save = stats["total_checked"]


def collatz_trajectory(n):
    """Full Collatz trajectory for n. Returns (list, stop_time, max_val, ok)."""
    if n <= 0:
        return [], 0, 0, False
    traj = [n]
    cur, stop, mx = n, 0, n
    while cur != 1:
        cur = cur // 2 if cur % 2 == 0 else 3 * cur + 1
        traj.append(cur)
        stop += 1
        if cur > mx:
            mx = cur
        if stop > 10_000_000:
            return traj, stop, mx, False
    return traj, stop, mx, True


def collatz_analyze(n):
    """Returns (hit, depth, stop, mx, length, ok)."""
    mod9 = n % 9
    if n % 24 != 0 or mod9 not in HOT_MOD9:
        return False, "SKIP", 0, 0, 0, False
    traj, stop, mx, ok = collatz_trajectory(n)
    if ok:
        depth = "BREACH" if mod9 in (0, 3, 6) else "STABLE"
        return True, depth, stop, mx, len(traj), True
    return False, "ANOMALY", 0, 0, 0, False


n0 = max(24, ((start_n + 23) // 24) * 24)
end_n = start_n + CHUNK_SIZE
ckpt = time.time()
anomalies = []
total_cands = (end_n - n0) // 24
print(f"Stride-24: n={n0:,} to {end_n:,} ({total_cands:,} candidates)")

try:
    for n in range(n0, end_n, 24):
        hit, depth, stop, mx, tlen, ok = collatz_analyze(n)
        stats["total_checked"] += 1
        if hit:
            trajectories.append({
                "n": n, "mod9": n % 9, "depth": depth,
                "stopping_time": stop, "max_value": mx,
                "trajectory_length": tlen,
                "growth": round(mx / n, 6) if n > 0 else 0,
                "ts": datetime.now().isoformat()
            })
            stats["max_stop"] = max(stats["max_stop"], stop)
            stats["max_val"] = max(stats["max_val"], mx)
            stats["stable" if "STABLE" in depth else "breach"] += 1
        elif depth == "ANOMALY":
            anomalies.append(n)
            stats["neutral"] += 1
        cands = stats["total_checked"] - last_save
        if cands >= SAVE_INTERVAL:
            el = time.time() - ckpt
            rate = cands / el if el > 0 else 0
            OUTPUT.write_text(json.dumps({
                "last_n": n, "trajectories": trajectories[-1000:],
                "stats": stats, "rate": round(rate),
                "ts": datetime.now().isoformat(), "anomalies": len(anomalies)
            }, indent=2))
            pct = (stats["total_checked"] - chunk_base) / max(1, total_cands) * 100
            print(f"  [{pct:.1f}%] n={n:,} | {len(trajectories)} | "
                  f"S:{stats['stable']} B:{stats['breach']} | stop={stats['max_stop']} | {rate:.0f}/s")
            last_save = stats["total_checked"]
            ckpt = time.time()
except KeyboardInterrupt:
    print("Interrupted")
except Exception as e:
    print(f"Error: {e}")

OUTPUT.write_text(json.dumps({
    "last_n": end_n, "trajectories": trajectories, "stats": stats,
    "anomalies": anomalies, "done": True, "ts": datetime.now().isoformat(),
    "checked": stats["total_checked"]
}, indent=2))

rt = time.time() - RUN_START
ct = stats["total_checked"]
hr = len(trajectories) / max(1, ct) * 100
print("\n" + "=" * 60)
print("COLLATZ SIEVE - COMPLETE")
print(f"Runtime: {rt/3600:.2f}h | Checked: {ct:,} | Found: {len(trajectories)} ({hr:.1f}%)")
print(f"STABLE: {stats['stable']} | BREACH: {stats['breach']} | Anomalies: {len(anomalies)}")
print(f"Max stop: {stats['max_stop']} | Max val: {stats['max_val']}")
print("=" * 60)
