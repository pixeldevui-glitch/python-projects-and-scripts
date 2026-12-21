# Python Sliding-Window Rate Limiter (Stop Brute-Force Hacks)

Blocks 10,000/sec password-guessing bots after `3` failed attempts using HTTP `429 Too Many Requests` + exponential backoff (`60s * 2^strikes`).

```bash
python rate_limiter.py
```
