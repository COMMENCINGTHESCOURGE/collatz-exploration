# Vinculum Analysis — Collatz Exploration

## The Vinculum Lens

Every measurement in this system is a vinculum — a ratio that preserves structure across scale:

| Ratio | What it measures | Preserves | Sacrifices |
|-------|-----------------|-----------|------------|
| trajectory_length / seed_n | Growth rate | Integer trajectory shape | Absolute magnitude |
| max_value / seed_n | Divergence amplitude | Relative ceiling | Raw peak memory |
| verified / total | Solution quality | Trust boundary | Throughput |
| mod9_class / total | Corridor coverage | Classification distribution | Per-n detail |

## Hot Corridor Sieve

The Collatz search space is partitioned by mod-24 and mod-9. Only n ≡ 0 (mod 24) with mod9 ∈ {0,3,6} enters the hot corridor — 1/72 of the full integer space. This is the vinculum of density:

```
corridor_density = hot_candidates / total_candidates = 1/72 ≈ 1.39%
```

Preserves: hit rate by focusing on proven divergence corridors.
Sacrifices: exhaustive coverage of the full integer space.

## Stride-24 Partitioning

```
same seed + same survivor list = same partition
```

This is parallel transport applied to integer trajectories. The stride is the vinculum connecting seed to partition, guaranteeing zero-conflict distributed execution.

## Convergence Guarantee

For every n processed, the trajectory terminates at 1 or is flagged as ANOMALY. The self-verification mode validates each step by integer arithmetic — no floating point.

## Entity

| Field | Value |
|-------|-------|
| Copyright | Guinea Pig Trench LLC |
| R&D Entity | Guinea Pig Trench LLC (PA, #13674084) |
| Credit Facility | Truth Holds Enterprise (PA #7049023) |
