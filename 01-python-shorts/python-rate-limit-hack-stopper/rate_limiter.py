import time
from collections import defaultdict, deque


class SlidingWindowRateLimiter:
    """Blocks brute-force bots using sliding-window hit count + exponential backoff."""

    def __init__(self, max_attempts: int = 3, base_lock_sec: int = 60):
        self.max_attempts = max_attempts
        self.base_lock_sec = base_lock_sec
        self.hits = defaultdict(deque)
        self.strikes = defaultdict(int)
        self.blocked_until = {}

    def attempt_login(self, ip: str, password: str, now: float) -> tuple[int, str]:
        if now < self.blocked_until.get(ip, 0):
            wait = int(self.blocked_until[ip] - now)
            return 429, f"IP Rate Limited — retry in {wait}s"

        # Clean attempts older than 60s
        q = self.hits[ip]
        while q and now - q[0] > 60:
            q.popleft()

        if password == "super_secret_2026":
            self.hits[ip].clear()
            return 200, "Authenticated"

        q.append(now)
        if len(q) >= self.max_attempts:
            lock = self.base_lock_sec * (2 ** self.strikes[ip])
            self.strikes[ip] += 1
            self.blocked_until[ip] = now + lock
            return 429, f"Blocked after {self.max_attempts} fails! Backoff: {lock}s"

        return 401, f"Invalid ({self.max_attempts - len(q)} tries left)"


if __name__ == "__main__":
    limiter = SlidingWindowRateLimiter(max_attempts=3)
    t0 = time.time()
    for i, guess in enumerate(["123456", "admin123", "qwerty", "password", "super_secret_2026"], start=1):
        code, msg = limiter.attempt_login("203.0.113.42", guess, t0 + i * 0.1)
        print(f"Attempt #{i} ({guess:18s}) -> HTTP {code}: {msg}")
