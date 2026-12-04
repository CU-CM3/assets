"""Render the CM3 logo and square icons with rsvg-convert."""

from pathlib import Path
from subprocess import check_output
from xml.etree import ElementTree


BRANDING = Path(__file__).resolve().parent


def export_png(svg, width, destination):
    png = check_output(
        ["rsvg-convert", "--width", str(width)],
        input=svg,
    )
    destination.write_bytes(png)


if __name__ == "__main__":
    artwork = (BRANDING / "logos" / "cm3.svg").read_bytes()
    for width in (170, 425, 850, 1700):
        export_png(artwork, width, BRANDING / "logos" / f"cm3-logo-{width}.png")

    # A square viewport centers the original viewBox and preserves the artwork's proportions.
    ElementTree.register_namespace("", "http://www.w3.org/2000/svg")
    square = ElementTree.fromstring(artwork)
    square.set("width", "512")
    square.set("height", "512")
    square.set("preserveAspectRatio", "xMidYMid meet")
    icon = ElementTree.tostring(square)
    for size in (16, 32, 48, 64, 128, 180, 192, 256, 512):
        export_png(icon, size, BRANDING / "icons" / f"cm3-icon-{size}.png")
