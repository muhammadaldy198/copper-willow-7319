# SPDX-License-Identifier: MIT
import subprocess, sys, pathlib
root = pathlib.Path(__file__).resolve().parent
def test_entry():
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([sys.executable, str(root/"main.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    t = out.read_text(encoding="utf-8")
    assert 1 <= len(t) <= 1000, len(t)
    assert t.strip()
    for n in ["bergamot","Sichuan","lavender","star anise","ambroxan","vanilla"]:
        assert n.lower() in t.lower(), n
    for n in ["patch", "flammable", "window", "store", "21 days", "48 hours", "blotter", "8 hours"]:
        assert n.lower() in t.lower(), n
    # redo6 structure: bergamot enters only at the day-21 marriage (after jar two), unlike redo5 jar-two
    assert t.index("Day 21") < t.index("bergamot 4.0 ml"), t
    assert t.index("Jar two, base only") < t.index("Day 21") < t.index("bergamot 4.0 ml")
    # bottled blotter control loop present, unlike redo4/redo5 (no blotter-at-bottling)
    assert "if the pepper dies before the lavender" in t
    assert "12 ml of that marriage with 18 ml" in t and "12% scent" in t
    assert 12 + 18 == 30
    # no refill tail (redo5 template); last informative token is the tape tag, nothing after
    assert "refill" not in t.lower()
    assert t.endswith("round the neck"), t[-40:]
    print("chars", len(t), "bytes", len(t.encode()))
if __name__ == "__main__":
    test_entry(); print("OK")
