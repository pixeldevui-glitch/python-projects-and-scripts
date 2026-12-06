"""
Generate Custom Neon Gradient QR Codes in 10 Lines of Python!
Install dependencies: pip install qrcode[pil]
Run: python neon_qr.py
"""

import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.colormasks import RadialGradiantColorMask


def generate_neon_qr(url: str, output_file: str = "neon_qr.png") -> None:
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=14,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(
        image_factory=StyledPilImage,
        color_mask=RadialGradiantColorMask(
            back_color=(10, 15, 28),
            center_color=(0, 240, 255),
            edge_color=(168, 85, 247),
        ),
    )
    img.save(output_file)
    print(f"✅ Neon QR Code saved to {output_file}!")


if __name__ == "__main__":
    generate_neon_qr("https://youtube.com/@pixeldev-UI")
