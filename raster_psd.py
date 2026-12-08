"""Fallback: build a layered PSD (named layers + folders) from PNG layers, in pure Python (Pillow only).

Use this ONLY when the HTML export engine cannot be used. Text here is raster (not editable type).

layers.json (bottom layer first):
[
  {"name": "Background", "file": "bg.png"},
  {"group": "Cards", "layers": [
      {"name": "Card 1", "file": "card1.png"},
      {"name": "Card 2", "file": "card2.png"}
  ]},
  {"name": "Headline", "file": "headline.png"}
]
Every PNG is full canvas size (W x H) with transparency; empty areas are trimmed automatically.

Usage:  python raster_psd.py layers.json merged.png out.psd
"""
import json, struct, sys
from PIL import Image


def packbits(row):
    out = bytearray(); i = 0; n = len(row)
    while i < n:
        j = i
        while j + 1 < n and row[j + 1] == row[i] and j - i < 127: j += 1
        if j > i:
            out.append((257 - (j - i + 1)) & 255); out.append(row[i]); i = j + 1
        else:
            j = i
            while j < n and j - i < 128 and not (j + 1 < n and row[j] == row[j + 1]): j += 1
            if j == i: j = i + 1
            out.append(j - i - 1); out += row[i:j]; i = j
    return bytes(out)


def rle(ch):
    w, h = ch.size; raw = ch.tobytes()
    rows = [packbits(raw[y * w:(y + 1) * w]) for y in range(h)]
    return struct.pack('>H', 1) + b''.join(struct.pack('>H', len(r)) for r in rows) + b''.join(rows)


def pascal(s):
    b = s.encode('latin-1', 'replace')[:255]; d = bytes([len(b)]) + b
    return d + b'\0' * ((4 - len(d) % 4) % 4)


def luni(s):
    d = struct.pack('>I', len(s)) + s.encode('utf-16-be')
    d += b'\0' * ((4 - len(d) % 4) % 4)
    return b'8BIMluni' + struct.pack('>I', len(d)) + d


def lsct(kind):
    return b'8BIMlsct' + struct.pack('>I', 4) + struct.pack('>I', kind)


def record(name, img=None, section=None, base='.'):
    """Return (layer record bytes, channel data bytes)."""
    if img is None:  # empty layer (group start/end)
        top = left = bottom = right = 0
        chans = [(-1, b''), (0, b''), (1, b''), (2, b'')]
        data = [(cid, struct.pack('>H', 0)) for cid, _ in chans]
    else:
        im = Image.open(base + '/' + img).convert('RGBA')
        bb = im.getchannel('A').getbbox() or (0, 0, 1, 1)
        im = im.crop(bb); left, top, right, bottom = bb
        data = [(-1, rle(im.getchannel('A'))), (0, rle(im.getchannel('R'))),
                (1, rle(im.getchannel('G'))), (2, rle(im.getchannel('B')))]
    rec = struct.pack('>iiiiH', top, left, bottom, right, 4)
    for cid, d in data: rec += struct.pack('>hI', cid, len(d))
    extra = struct.pack('>I', 0) + struct.pack('>I', 0) + pascal(name) + luni(name)
    if section is not None: extra += lsct(section)
    flags = 0x08 if section == 3 else 0  # hidden divider
    rec += b'8BIMnorm' + struct.pack('>BBBB', 255, 0, flags, 0) + struct.pack('>I', len(extra)) + extra
    return rec, b''.join(d for _, d in data)


def flatten(items, base):
    out = []
    for it in items:
        if 'group' in it:
            out.append(record('</Layer group>', None, 3, base))   # bottom of the folder
            out += flatten(it['layers'], base)
            out.append(record(it['group'], None, 1, base))        # the folder itself (open)
        else:
            out.append(record(it['name'], it['file'], None, base))
    return out


def main(spec, merged, out):
    import os
    base = os.path.dirname(os.path.abspath(spec))
    items = json.load(open(spec))
    m = Image.open(merged).convert('RGB'); W, H = m.size
    recs = flatten(items, base)
    li = struct.pack('>h', len(recs)) + b''.join(r for r, _ in recs) + b''.join(d for _, d in recs)
    if len(li) % 2: li += b'\0'
    lmi = struct.pack('>I', len(li)) + li + struct.pack('>I', 0)
    psd = b'8BPS' + struct.pack('>H6xHIIHH', 1, 3, H, W, 8, 3)
    psd += struct.pack('>I', 0) + struct.pack('>I', 0)
    psd += struct.pack('>I', len(lmi)) + lmi
    psd += struct.pack('>H', 0) + b''.join(m.getchannel(c).tobytes() for c in 'RGB')
    open(out, 'wb').write(psd)
    print('wrote', out, len(recs), 'records')


if __name__ == '__main__':
    main(*sys.argv[1:4])
