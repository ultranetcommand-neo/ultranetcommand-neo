"""Run with Python 3 to regenerate a matched pair of synthetic listening examples."""
import math
import struct
import wave
from pathlib import Path

RATE = 48000
SECONDS = 3
HERE = Path(__file__).resolve().parent

def synthesize(rpm, tabs):
    # Ideal steady speed, identical tabs, one click per tab, no missed clicks.
    period, remainder = divmod(60 * RATE, rpm * tabs)
    assert not remainder
    def sample(i):
        t = (i % period) / RATE
        envelope = math.exp(-420 * t)
        return round(13500 * envelope * math.sin(2 * math.pi * 1200 * t))
    return b"".join(struct.pack("<h", sample(i)) for i in range(RATE * SECONDS))

if __name__ == "__main__":
    a, b = synthesize(1200, 1), synthesize(600, 2)
    assert a == b and a != synthesize(600, 1)
    for label, data in [("a", a), ("b", b)]:
        with wave.open(str(HERE / f"rotor-{label}.wav"), "wb") as f:
            f.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
            f.writeframes(data)
    print("Both recordings match, and the slower one-tab control differs.")
