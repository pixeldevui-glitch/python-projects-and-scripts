def xor_crypt(data: bytes, key: int = 0x5A) -> bytes:
    """XOR is self-inverse: running it twice with the same key restores the original bytes."""
    return bytes(b ^ key for b in data)


if __name__ == "__main__":
    message = b"MEET AT 9PM"
    encrypted = xor_crypt(message, key=0x5A)
    decrypted = xor_crypt(encrypted, key=0x5A)

    print("Original :", message.decode("utf-8"))
    print("Encrypted:", " ".join(f"{b:02X}" for b in encrypted))
    print("Decrypted:", decrypted.decode("utf-8"))
