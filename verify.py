"""Check every v1 asset using the bundled manifest. No network access."""
from pathlib import Path
import hashlib, sys
base = Path(sys.argv[1] if len(sys.argv)>1 else '.')
rows = Path(__file__).with_name('SHA256SUMS.txt').read_text().splitlines()
bad = []
for row in rows:
    sha, name = row.split()
    h = hashlib.sha256()
    try:
        with (base/name).open('rb') as f:
            if f.read(4)!=b'EG3N':
                bad.append(name)
                continue
            f.seek(0)
            for chunk in iter(lambda:f.read(1024*1024), b''):
                h.update(chunk)
        if h.hexdigest()!=sha:
            bad.append(name)
    except OSError:
        bad.append(name)
if len(rows)!=33 or bad:
    raise SystemExit('请检查清单及文件 '+', '.join(bad))
print('33 个路网包均通过文件头和 SHA-256 校验')
