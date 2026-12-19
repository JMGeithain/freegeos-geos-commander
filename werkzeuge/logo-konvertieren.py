#!/usr/bin/env python3
"""Nicos Logo (JPEG, weisser Hintergrund) in einen GEOS-Moniker verwandeln.

Ergebnis: VCGeos/vcnicologo.goh mit @visMoniker VCNicoLogo.
- Das Ovalinnere bleibt weiss, ausserhalb des Ovals ist die Maske 0,
  dort scheint der Dialoghintergrund durch (kein weisses Rechteck).
- Farben werden auf die 16 GEOS-Farben reduziert (4 Bit je Pixel),
  Maske und Farbdaten zeilenweise verschraenkt wie bei den
  uebrigen GEOS-Logo-Monikern.
Aufruf: python3 werkzeuge/logo-konvertieren.py bilder/nico-schu-logo.jpg
"""
import sys
from PIL import Image

# Farbpalette der 4-Bit-Bitmap (Index: RGB). Die Indizes folgen den
# GEOS-Farbkonstanten aus Include/color.def und der Standardpalette
# defaultPalette in Library/Kernel/Graphics/graphicsTables.asm:
# 1=C_BLUE (0,0,170), 9=C_LIGHT_BLUE (85,85,255),
# 11=C_LIGHT_CYAN (85,255,255), 15=C_WHITE.
# Achtung: 4=C_RED, 6=C_BROWN, 12=C_LIGHT_RED, 14=C_YELLOW - damit
# wirkte das Logo auf Johannes' GlobalPC gelb/braun statt blau/weiss
# (gemeldet 18.12.2026, behoben in 1.2.2). In den Basebox-Screenshots
# fiel das nicht auf, weil die X11-Aufnahme Rot und Blau vertauscht;
# Screenshot-Farben also immer mit vertauschtem R/B lesen.
PALETTE = {
    0: (0, 0, 0),        # C_BLACK (Schrift)
    1: (0, 0, 170),      # C_BLUE (dunkler Ovalrand, Schrift)
    9: (85, 85, 255),    # C_LIGHT_BLUE (heller Ring, Bildschirm)
    11: (85, 255, 255),  # C_LIGHT_CYAN (Bildschirm-Verlauf hell)
    8: (85, 85, 85),     # C_DARK_GRAY (Kanten)
    7: (170, 170, 170),  # C_LIGHT_GRAY (Kanten)
    15: (255, 255, 255), # C_WHITE (Ovalinneres)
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
