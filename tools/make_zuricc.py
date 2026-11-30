import sys
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen

src, out, wname = sys.argv[1], sys.argv[2], sys.argv[3]
DISPLAY = len(sys.argv) > 4 and sys.argv[4] == 'display'
f = TTFont(src)
glyf = f['glyf']; gs = f.getGlyphSet()

def contour_bounds(name):
    rp = DecomposingRecordingPen(gs); gs[name].draw(rp)
    # split into contours
    contours, cur = [], []
    for op, args in rp.value:
        cur.append((op, args))
        if op in ('closePath', 'endPath'):
            contours.append(cur); cur = []
    res = []
    for c in contours:
        pts = [p for op, a in c for p in a]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        res.append((c, (min(xs), min(ys), max(xs), max(ys))))
    return res

def diamond(pen, b):
    # 45° square, diagonal 1.2x the dot's width, bottom tip on the dot's bottom
    x0, y0, x1, y1 = b
    side = min(x1 - x0, y1 - y0); d = side * 1.2
    cx, cy = (x0 + x1) / 2, y0 + d / 2; h = d / 2
    pen.moveTo((round(cx), round(cy - h))); pen.lineTo((round(cx - h), round(cy)))
    pen.lineTo((round(cx), round(cy + h))); pen.lineTo((round(cx + h), round(cy)))
    pen.closePath()

def square(pen, b):
    x0, y0, x1, y1 = b
    side = min(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    h = side / 2
    pen.moveTo((round(cx - h), round(cy - h))); pen.lineTo((round(cx - h), round(cy + h)))
    pen.lineTo((round(cx + h), round(cy + h))); pen.lineTo((round(cx + h), round(cy - h)))
    pen.closePath()

def rebuild(name, is_dot, shape=None):
    shape = shape or square
    pen = TTGlyphPen(gs)
    for c, b in contour_bounds(name):
        if is_dot(b):
            shape(pen, b)
        else:
            for op, args in c: getattr(pen, op)(*args)
    glyf[name] = pen.glyph()

# 1) Square dots — the Europaallee signature: every round dot becomes a square
rebuild('period', lambda b: True, diamond)   # full stop (and so colon, ellipsis): a diamond
rebuild('dotaccent', lambda b: True)
for n in ('exclam', 'question', 'exclamdown', 'questiondown'):
    if n in glyf.keys():
        cb = contour_bounds(n)
        smallest = min(cb, key=lambda t: (t[1][2]-t[1][0])*(t[1][3]-t[1][1]))[1]
        rebuild(n, lambda b, s=smallest: b == s, diamond)


# 1b) Ticks: apostrophe and comma become a slanted cut bar (same footprint)
def slab(name, lean):
    (c, b), = contour_bounds(name)[:1]
    x0, y0, x1, y1 = b; w = x1 - x0
    pen = TTGlyphPen(gs)
    if lean > 0:
        pts = [(x0, y0), (x0 + .44*w, y1), (x1, y1), (x1 - .44*w, y0)]
    else:
        pts = [(x0 + .44*w, y0), (x0, y1), (x1 - .44*w, y1), (x1, y0)]
    pen.moveTo(tuple(map(round, pts[0])))
    for p in pts[1:]: pen.lineTo(tuple(map(round, p)))
    pen.closePath(); glyf[name] = pen.glyph()
slab('quoteright', 1)
if 'quoteleft' in glyf.keys(): slab('quoteleft', -1)

# 1c) Display only: the split-flap cut, a horizontal gap at half cap height through every glyph
if DISPLAY:
    import pathops
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    cap = f['OS/2'].sCapHeight; mid = cap / 2; gap = 56
    gs = f.getGlyphSet()
    new = {}
    for gname in f.getGlyphOrder():
        rp = DecomposingRecordingPen(gs); gs[gname].draw(rp)
        if not rp.value: continue
        p = pathops.Path(); rp.replay(p.getPen())
        adv = f['hmtx'][gname][0]
        band = pathops.Path(); bp = band.getPen()
        bp.moveTo((-1000, mid - gap/2)); bp.lineTo((-1000, mid + gap/2)); bp.lineTo((adv + 1000, mid + gap/2)); bp.lineTo((adv + 1000, mid - gap/2)); bp.closePath()
        res = pathops.op(p, band, pathops.PathOp.DIFFERENCE)
        tp = TTGlyphPen(None); res.draw(Cu2QuPen(tp, 1.0, reverse_direction=False))
        new[gname] = tp.glyph()
    for gname, g in new.items(): glyf[gname] = g

# 2) Tabular figures by default — countdowns never jitter
tnum = {}
for fr in f['GSUB'].table.FeatureList.FeatureRecord:
    if fr.FeatureTag == 'tnum':
        for li in fr.Feature.LookupListIndex:
            for st in f['GSUB'].table.LookupList.Lookup[li].SubTable:
                if hasattr(st, 'mapping'): tnum.update(st.mapping)
for table in f['cmap'].tables:
    for cp, g in list(table.cmap.items()):
        if g in tnum: table.cmap[cp] = tnum[g]

# 2b) Expose the arrow glyph (→) that the subset left unmapped
for table in f['cmap'].tables:
    if table.isUnicode() and 'arrowright' in glyf.keys():
        table.cmap.setdefault(0x2192, 'arrowright')

# 3) Rename to Zuricc (OFL derivative; base font has no Reserved Font Name)
name = f['name']
fam, sub = ('Zuricc Display' if DISPLAY else 'Zuricc'), wname
full = f'{fam} {wname}'
ps = fam.replace(' ', '') + '-' + wname
for rec in list(name.names):
    if rec.nameID in (1, 2, 3, 4, 6, 16, 17, 21, 22, 25):
        name.removeNames(nameID=rec.nameID)
legacy_sub = 'Regular' if wname in ('Regular',) else ('Bold' if wname == 'Bold' else 'Regular')
legacy_fam = fam if wname in ('Regular', 'Bold') else f'{fam} {wname}'
for nid, val in [(1, legacy_fam), (2, legacy_sub), (3, f'1.000;ZURICC;{ps}'), (4, full), (6, ps), (16, fam), (17, sub)]:
    name.setName(val, nid, 3, 1, 0x409)
name.setName('Zuricc is a modified version of Inter Tight (c) The Inter Project Authors, under the SIL Open Font License 1.1. Changes: square dots, slanted-bar ticks, default tabular figures' + ('; split-flap cut at half cap height' if DISPLAY else '') + '.', 5, 3, 1, 0x409)
if 'STAT' in f: del f['STAT']
f.flavor = 'woff2'
f.save(out)
print('ok', out)
