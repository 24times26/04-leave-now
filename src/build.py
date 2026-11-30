"""Build index.html: embeds the Zuricc fonts into src/app.html.
Run from the repo root:  python3 src/build.py"""
import base64, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'src' / 'app.html').read_text(encoding='utf-8')
for key, fn in [('Regular', 'Zuricc-Regular'), ('Bold', 'Zuricc-Bold'),
                ('DisplayBlack', 'ZuriccDisplay-Black'), ('Black', 'Zuricc-Black')]:
    data = base64.b64encode((root / 'fonts' / f'{fn}.woff2').read_bytes()).decode()
    s = s.replace(f'__FONT_{key}__', data)
(root / 'index.html').write_text(s, encoding='utf-8')
print('index.html written,', len(s), 'bytes')
