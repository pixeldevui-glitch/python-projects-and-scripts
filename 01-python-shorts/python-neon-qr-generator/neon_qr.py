"""
Custom Neon Gradient + Center Logo QR Generator in Python
Dependencies: pip install qrcode[pil] pillow
"""

import qrcode
from PIL import Image, ImageDraw
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask


def generate_neon_qr(url: str, output_file: str = "pixeldev_neon_qr.png") -> None:
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=14,
        border=3,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=RoundedModuleDrawer(),
        color_mask=RadialGradiantColorMask(
            back_color=(7, 11, 24),
            center_color=(56, 189, 248),
            edge_color=(168, 85, 247),
        ),
    ).convert("RGBA")

    # Optional crisp center badge
    w, h = img.size
    draw = ImageDraw.Draw(img)
    pad = w // 8
    draw.rounded_rectangle(
        [w // 2 - pad, h // 2 - pad, w // 2 + pad, h // 2 + pad],
        radius=16,
        fill=(7, 11, 24, 255),
        outline=(56, 189, 248, 255),
        width=4,
    )

    img.save(output_file)
    print(f"Saved custom neon QR -> {output_file}")


if __name__ == "__main__":
    generate_neon_qr("https://github.com/pixeldevui-glitch")
