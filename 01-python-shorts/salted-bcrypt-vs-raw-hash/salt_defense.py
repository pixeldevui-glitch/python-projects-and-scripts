import hashlib
import os


def unsalted_sha256(password: str) -> str:
    """INSECURE: Same password always produces identical hash across all users."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def salted_pbkdf2_or_bcrypt(password: str) -> str:
    """
    SECURE: Unique 16-byte random salt per user defeats Rainbow Tables.
    Uses stdlib hashlib.pbkdf2_hmac (zero external dependencies), or bcrypt if installed.
    """
    try:
        import bcrypt  # type: ignore

        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt(12)).decode("utf-8")
    except ImportError:
        salt = os.urandom(16)
        dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 310_000)
        return f"$pbkdf2-sha256$310000${salt.hex()}${dk.hex()}"


if __name__ == "__main__":
    leaked_users = ["alice@mail", "bob@mail", "sam@mail"]
    shared_pw = "admin123"

    print("=== BAD: Unsalted SHA-256 (1 Rainbow Table lookup cracks ALL 3!) ===")
    for user in leaked_users:
        print(f"{user:12s} -> {unsalted_sha256(shared_pw)[:24]}...")

    print("\n=== GOOD: Unique Random Salt Per User (0 Rainbow Table matches!) ===")
    for user in leaked_users:
        print(f"{user:12s} -> {salted_pbkdf2_or_bcrypt(shared_pw)[:36]}...")
