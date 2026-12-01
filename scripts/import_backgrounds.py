#!/usr/bin/env python3
"""Import generated tool-slide backgrounds into photos/ and approved_photos.txt.

    python3 scripts/import_backgrounds.py ~/Desktop/toolbg-refill/results

Takes every image in <dir>/tb*/ , crops it to 1080x1440 and saves it as
photos/gen_<id>.jpg, then appends the name to assets/approved_photos.txt.
New photos have never been used, so the least-used rotation posts them first.
"""
import sys, uuid
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent


def main(src):
    approved = ROOT / 'assets' / 'approved_photos.txt'
    names = []
    for d in sorted(p for p in Path(src).expanduser().iterdir() if p.is_dir() and p.name.startswith('tb')):
        for f in sorted(d.iterdir()):
            if f.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
                continue
            im = ImageOps.fit(ImageOps.exif_transpose(Image.open(f)).convert('RGB'), (1080, 1440), Image.LANCZOS)
            name = f'gen_{uuid.uuid4().hex[:10]}.jpg'
            im.save(ROOT / 'photos' / name, quality=85)
            names.append(name)
    if names:
        with open(approved, 'a') as fh:
            fh.write(''.join(n + '\n' for n in names))
    print(f'imported {len(names)} backgrounds; {sum(1 for l in open(approved) if l.strip())} approved in total')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '~/Desktop/toolbg-refill/results')
