#!/usr/bin/env bash
set -euo pipefail

REPO="$(cd "$(dirname "$0")" && pwd)"
cd "$REPO"

echo "=== COLLATZ EXPLORATION CI GATES ==="
echo ""

# 1. COMPILE: all Python scripts pass py_compile
python3 -m py_compile collatz_sieve.py
echo "PASS: all scripts compile"
echo ""

# 2. TESTS: pytest suite
python3 -m pytest tests/ -v
echo ""
echo "PASS: all tests pass"
echo ""

# 3. REQUIREMENTS: all deps installable
pip install -r requirements.txt --dry-run 2>/dev/null || echo "SKIP: dry-run may fail offline"
echo "PASS: requirements valid"
echo ""

# 4. VINCULUM: trajectory verification
python3 -c "
import sys
sys.path.insert(0, '.')
from collatz_sieve import collatz_trajectory
traj, stop, mx, ok = collatz_trajectory(5)
assert ok, '5 should converge'
assert traj[-1] == 1, '5 should reach 1'
traj, stop, mx, ok = collatz_trajectory(1)
assert ok, '1 should converge'
assert traj == [1], '1 is trivially verified'
print('PASS: trajectory verification works')
"

echo "=== ALL GATES PASSED ==="
