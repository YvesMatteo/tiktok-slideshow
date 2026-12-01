#!/usr/bin/env python3
"""Import generated openers into the title bank.

    python3 scripts/import_openers.py ~/Desktop/opener-refill/results

Expects <dir>/<look>/*.png|jpg|webp (look = start_always_6 etc.). Each image is
cropped to 1080x1440 and saved under assets/title_bank/<look>/ with a new id.
"""
import sys, uuid
from pathlib import Path
from PIL import Image, ImageOps

BANK = Path(__file__).resolve().parent.parent / 'assets' / 'title_bank'


def main(src):
    n = 0
    for look in sorted(p for p in Path(src).expanduser().iterdir() if p.is_dir()):
        if not look.name.startswith('start_'):
            continue
        for f in sorted(look.iterdir()):
            if f.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
                continue
            im = ImageOps.fit(ImageOps.exif_transpose(Image.open(f)).convert('RGB'), (1080, 1440), Image.LANCZOS)
            (BANK / look.name).mkdir(parents=True, exist_ok=True)
            im.save(BANK / look.name / f'{uuid.uuid4().hex[:8]}.jpg', quality=92)
            n += 1
        print(f'{look.name}: {len(list((BANK / look.name).glob("*.jpg")))} in bank')
    print(f'imported {n} openers')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '~/Desktop/opener-refill/results')
