"""Verify the shipped ZIP files and install their contents without replacing user data."""
import hashlib
import json
import shutil
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
LIB = ASSETS / 'library'

def unpack():
    if (LIB / 'index.html').is_file() and (LIB/'data/catalog.js').is_file():
        return LIB
    if LIB.exists():
        raise SystemExit('目标目录已有其他文件。请先备份并移走 assets/library，再重新运行。')
    manifest = json.loads((ASSETS/'manifest.json').read_text(encoding='utf8'))
    missing = [name for name in manifest if not (ROOT/name).is_file()]
    if missing:
        raise SystemExit('缺少分包，请下载 GitHub Release 附件 ai-character-library-dabingdexiaowu.zip。缺少 '+', '.join(missing))
    work = Path(tempfile.mkdtemp(dir=ASSETS))
    try:
        for name,digest in manifest.items():
            archive = ROOT/name
            if archive.parent!=ROOT or hashlib.sha256(archive.read_bytes()).hexdigest()!=digest:
                raise SystemExit('校验不通过，请重新下载 '+name)
            with zipfile.ZipFile(archive) as z:
                for entry in z.infolist():
                    target = (work/entry.filename).resolve()
                    if work not in target.parents or target.exists() or entry.is_dir():
                        raise SystemExit('异常或重复路径 '+entry.filename)
                    target.parent.mkdir(parents=True,exist_ok=True)
                    with z.open(entry) as inp, target.open('xb') as out:
                        shutil.copyfileobj(inp,out)
        catalog = (work/'data/catalog.js').read_text(encoding='utf8')
        rows = json.JSONDecoder().raw_decode(catalog[len('const rows='):])[0]
        portraits = [x for x in rows if x['k']==0]
        if len(rows)!=12383 or len(portraits)!=1606 or any(not (work/x['原图']).is_file() for x in portraits):
            raise SystemExit('图库不完整，未安装。')
        work.rename(LIB)
    finally:
        if work.exists():
            shutil.rmtree(work)
    return LIB

if __name__ == '__main__':
    print(unpack()/'index.html')
