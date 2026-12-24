B62 = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def encode_base62(num: int) -> str:
    if num == 0:
        return B62[0]
    out = []
    while num > 0:
        out.append(B62[num % 62])
        num //= 62
    return "".join(reversed(out))


if __name__ == "__main__":
    db_id = 35_891_204
    short_code = encode_base62(db_id)
    print(f"DB ID {db_id:,} -> https://pxl.dev/{short_code}  (62^6 = {62**6:,} combos!)")
