#!/usr/bin/env python3
"""Nicos Logo (JPEG, weisser Hintergrund) in einen GEOS-Moniker verwandeln.

Ergebnis: VCGeos/vcnicologo.goh mit @visMoniker VCNicoLogo.
- Das Ovalinnere bleibt weiss, ausserhalb des Ovals ist die Maske 0,
  dort scheint der Dialoghintergrund durch (kein weisses Rechteck).
- Farben werden auf die 16 GEOS-Farben reduziert (4 Bit je Pixel),
  Maske und Farbdaten zeilenweise verschraenkt wie bei vcaboutlogo.goh.
Aufruf: python3 werkzeuge/logo-konvertieren.py bilder/nico-schu-logo.jpg
"""
import sys
from PIL import Image

# Farbpalette der 4-Bit-Bitmap (Index: RGB). Achtung: Die Reihenfolge
# ist nicht die der GEOS-Farbkonstanten (C_BLUE=1 usw.), sondern die
# EGA-Reihenfolge Rot=1, Gruen=2, Blau=4, hell=8; Index 6 ist ein
# dunkles Blaugruen statt Braun. Gemessen an einem Teststreifen mit
# allen 16 Indizes im Info-Fenster (Basebox, 18.12.2026).
PALETTE = {
    0: (0, 0, 0),        # schwarz
    4: (0, 0, 173),      # blau (dunkles Marineblau des Logos)
    6: (0, 85, 173),     # Blaugruen (heller Ring des Ovals)
    12: (82, 85, 255),   # hellblau
    14: (82, 255, 255),  # hellcyan (Bildschirm-Verlauf)
    8: (82, 85, 82),     # dunkelgrau
    7: (173, 170, 173),  # hellgrau (Kanten)
    15: (255, 255, 255), # weiss (Ovalinneres)
}
TARGET_W = 216           # lesbar, Dialog bleibt schmal genug fuer 640x480

def nearest(rgb):
    return min(PALETTE, key=lambda i: sum((a-b)**2 for a, b in zip(rgb, PALETTE[i])))

def main(src):
    im = Image.open(src).convert('RGB')
    # Oval-Begrenzung: nicht-weisse Pixel
    gray = im.convert('L')
    mask = gray.point(lambda v: 255 if v < 245 else 0)
    bbox = mask.getbbox()
    im = im.crop(bbox)
    w, h = im.size
    th = round(TARGET_W * h / w)
    if th % 2: th += 1
    small = im.resize((TARGET_W, th), Image.LANCZOS)
    px = small.load()
    cx, cy = TARGET_W / 2, th / 2
    data = []
    for y in range(th):
        row_mask = bytearray((TARGET_W + 7) // 8)
        row_col = bytearray(TARGET_W // 2)
        for x in range(TARGET_W):
            # Innerhalb des Ovals? Ellipse knapp innerhalb der Bildkanten,
            # damit der dunkle Ovalrand vollstaendig erhalten bleibt.
            inside = ((x - cx + 0.5) / (cx - 0.5))**2 + ((y - cy + 0.5) / (cy - 0.5))**2 <= 1.0
            if inside:
                row_mask[x // 8] |= 0x80 >> (x % 8)
                idx = nearest(px[x, y])
            else:
                idx = 15
            if x % 2 == 0:
                row_col[x // 2] |= idx << 4
            else:
                row_col[x // 2] |= idx
        data += row_mask + row_col
    total = len(data) + 6
    out = []
    out.append('/* Nicos Logo "Nico Schu Software" fuer das Info-Fenster,')
    out.append(' * ueber Johannes\' eigenem Logo. Aus bilder/nico-schu-logo.jpg')
    out.append(' * erzeugt mit werkzeuge/logo-konvertieren.py:')
    out.append(f' * {TARGET_W}x{th} Pixel, 16 GEOS-Farben (4 Bit), Transparenzmaske.')
    out.append(' * Das Ovalinnere bleibt weiss, ausserhalb des Ovals ist die')
    out.append(' * Maske 0, dort scheint der Dialoghintergrund durch.')
    out.append(' * Maske und Farbdaten sind zeilenweise verschraenkt. */')
    out.append('@visMoniker VCNicoLogo = {')
    out.append('    size = standard;')
    out.append('    style = icon;')
    out.append('    color = color4;')
    out.append('    aspectRatio = normal;')
    out.append(f'    cachedSize = {TARGET_W}, {th};')
    out.append('    gstring {')
    out.append(f'        GSDrawBitmapAtCP ({total}),')
    out.append(f'        Bitmap ({TARGET_W}, {th}, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),')
    for i in range(0, len(data), 12):
        out.append('        ' + ', '.join(f'0x{b:02X}' for b in data[i:i+12]) + ',')
    out.append('    }')
    out.append('};')
    open('VCGeos/vcnicologo.goh', 'w').write('\n'.join(out) + '\n')
    print(f'VCGeos/vcnicologo.goh: {TARGET_W}x{th}, {len(data)} Byte Daten')

if __name__ == '__main__':
    main(sys.argv[1])
