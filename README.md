# COLLATZ-EXPLORATION

**Part of the MANIFOLD field computation system.**
**Copyright (c) 2026 Guinea Pig Trench LLC**

---

Collatz hot corridor sieve — vinculum-seeded partitioned explorer, mod9-classified trajectory analysis.

The Collatz conjecture states that for every positive integer n, repeated application of:
- n → n/2 (if n is even)
- n → 3n+1 (if n is odd)

eventually reaches 1. This explorer partitions the search space using deterministic seeded boundaries, achieving zero-conflict parallel distribution across compute nodes.

This is the **vinculum operating on trajectories** — same algebraic skeleton as the Erdős-Straus solver, different substrate.

## Architecture

### The Hot Corridor Sieve

The sieve partitions work deterministically: same seed + same survivor list = same partition. This is **parallel transport** of trajectory problems across compute nodes — the manifold geometry of the solution space.

- **Stride-24**: exploits the mod-24 structure of trajectory divergence corridors
- **Mod9 classification**: STABLE (1,4,7), BREACH (0,3,6), NEUTRAL (2,5,8)
- **Seeded partitioning**: any node with the same seed produces identical work boundaries

### Components

| File | Purpose |
|------|---------|
| `collatz_sieve.py` | Primary sieve runner — stride-24, trajectory analysis |
| `traj_analyzer.py` | Stopping time, max trajectory, cycle detection |
| `progression.py` | Tracks trajectory discovery rate and corridor coverage |
| `verification.py` | Self-verification mode — validates every trajectory |
| `dashboard.html` | Live visualization of trajectory statistics |

## Quick Start

```bash
git clone https://github.com/COMMENCINGTHESCOURGE/collatz-exploration.git
cd collatz-exploration
python collatz_sieve.py --start 1 --end 1000000 --threads 8
```

## Verification

The solver includes a self-verification mode that validates every discovered trajectory satisfies the Collatz iteration rules. Every step is verified by integer arithmetic — NO floats.

## The Vinculum Connection

Every measurement in this system is a vinculum:

| Ratio | What it measures |
|-------|-----------------|
| trajectory_length / seed_n | Growth rate |
| max_value / seed_n | Divergence amplitude |
| verified / total | Solution quality |
| mod9_class / total | Corridor coverage |

Same vinculum operator, applied to trajectories instead of fields.

## Deployment

- **Kaggle**: `commencethescourge/collatz-hot-corridor-sieve` — GPU daily schedule
- **Colab**: Hot corridor notebook for T4/V100 runtime
- **Local**: Bare-metal runs with configurable thread count

## Entity

| Field | Value |
|-------|-------|
| Copyright | Guinea Pig Trench LLC |
| R&D Entity | Guinea Pig Trench LLC (PA, #13674084) |
| Credit Facility | Truth Holds Enterprise (PA #7049023) |
