def inspect_homograph_url(domain: str) -> tuple[bool, str]:
    ascii_puny = domain.encode("idna").decode("ascii")
    is_spoof = ascii_puny != domain.lower()
    return is_spoof, ascii_puny


if __name__ == "__main__":
    for url in ["apple.com", "аpple.com"]:  # 2nd uses Cyrillic 'а' (U+0430)
        spoof, puny = inspect_homograph_url(url)
        status = "🚨 PHISHING HOMOGRAPH" if spoof else "✅ SAFE ASCII"
        print(f"{url:12s} -> {puny:18s} | {status}")
