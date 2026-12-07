"""
Python Password Crack Time & Entropy Simulator (@pixeldev-UI)
Zero external dependencies — runs on any Python 3.8+ terminal.
"""
import math
import string
import time


def estimate_crack_time(password: str, guesses_per_sec: float = 12_480_000.0):
    pool = 0
    if any(c in string.ascii_lowercase for c in password):
        pool += 26
    if any(c in string.ascii_uppercase for c in password):
        pool += 26
    if any(c in string.digits for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += 33
    pool = max(pool, 10)

    combinations = pool ** len(password)
    entropy_bits = len(password) * math.log2(pool)
    seconds = combinations / guesses_per_sec
    return entropy_bits, combinations, seconds


def format_duration(sec: float) -> str:
    if sec < 1:
        return f"{sec:.4f} SECONDS (CRACKED INSTANTLY!)"
    if sec < 60:
        return f"{sec:.1f} SECONDS"
    if sec < 3600:
        return f"{sec / 60:.1f} MINUTES"
    if sec < 86400:
        return f"{sec / 3600:.1f} HOURS"
    if sec < 31_536_000:
        return f"{sec / 86400:.1f} DAYS"
    years = sec / 31_536_000
    if years < 100:
        return f"{years:.1f} YEARS"
    return f"{years / 100:,.0f} CENTURIES (UNBREAKABLE!)"


if __name__ == "__main__":
    print("=== PYTHON PASSWORD CRACK SIMULATOR ===")
    samples = ["123456", "hello2026", "K#9vP!2xQ@"]
    for pw in samples:
        bits, combos, secs = estimate_crack_time(pw)
        print(f"\nTarget: {pw!r}")
        print(f"  Entropy      : {bits:.1f} bits")
        print(f"  Combinations : {combos:,}")
        print(f"  Crack Time   : {format_duration(secs)}")
        time.sleep(0.4)
