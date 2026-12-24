"""Make a 3:2 JPEG thumbnail: python -m burrow.thumbnail SOURCE TARGET WIDTH"""

import sys

from PIL import Image, ImageOps


def main(argv: list[str]) -> int:
    """Write a center-cropped thumbnail of SOURCE to TARGET."""
    if len(argv) != 4 or not argv[3].isdigit() or not 40 <= int(argv[3]) <= 800:
        print(__doc__.strip(), "(WIDTH is 40 to 800 pixels)", file=sys.stderr)
        return 2
    source, target, width = argv[1], argv[2], int(argv[3])
    with Image.open(source) as image:
        thumbnail = ImageOps.fit(image.convert("RGB"), (width, width * 2 // 3))
    thumbnail.save(target, "JPEG", quality=85)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
