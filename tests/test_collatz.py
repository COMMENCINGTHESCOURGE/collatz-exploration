import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from collatz_sieve import collatz_trajectory, collatz_analyze

def test_trajectory_converges_small_n():
    for n in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 27, 100]:
        traj, stop, mx, ok = collatz_trajectory(n)
        assert ok, f"n={n} did not converge"
        assert traj[0] == n
        assert traj[-1] == 1

def test_trajectory_6():
    traj, stop, mx, ok = collatz_trajectory(6)
    assert ok
    assert traj == [6, 3, 10, 5, 16, 8, 4, 2, 1]
    assert stop == 8
    assert mx == 16

def test_trajectory_27():
    traj, stop, mx, ok = collatz_trajectory(27)
    assert ok
    assert mx == 9232
    assert stop == 111

def test_analyze_hot_corridor():
    hit, depth, stop, mx, tlen, ok = collatz_analyze(24)
    assert hit is True
    assert depth == "BREACH"
    assert ok is True

def test_analyze_skip():
    hit, depth, stop, mx, tlen, ok = collatz_analyze(25)
    assert hit is False
    assert depth == "SKIP"

def test_analyze_negative():
    traj, stop, mx, ok = collatz_trajectory(-5)
    assert ok is False
    assert traj == []

def test_analyze_zero():
    traj, stop, mx, ok = collatz_trajectory(0)
    assert ok is False
