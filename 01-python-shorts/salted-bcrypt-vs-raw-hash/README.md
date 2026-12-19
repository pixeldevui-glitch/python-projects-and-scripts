# Unsalted SHA-256 vs Salted Bcrypt / PBKDF2 Defense

Why hackers crack millions of leaked passwords in **0.01s**: without a random salt, two users with the same password generate the **exact same hash**.

## Run
```bash
python salt_defense.py
```
Optional: `pip install bcrypt` to output `$2b$12$...` bcrypt hashes (falls back cleanly to stdlib `hashlib.pbkdf2_hmac` with 310,000 iterations).
