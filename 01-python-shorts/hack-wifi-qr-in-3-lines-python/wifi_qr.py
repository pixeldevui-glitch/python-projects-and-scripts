def build_wifi_qr_payload(ssid: str, password: str, security: str = "WPA") -> str:
    return f"WIFI:T:{security};S:{ssid};P:{password};;"


if __name__ == "__main__":
    payload = build_wifi_qr_payload("Home5G", "MySecretPass2026")
    print("Wi-Fi QR Payload:", payload)
    try:
        import qrcode  # type: ignore
        qrcode.make(payload).save("guest_wifi.png")
        print("Saved guest_wifi.png!")
    except ImportError:
        print("Install `pip install qrcode[pil]` to save guest_wifi.png")
