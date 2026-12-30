"""Search a local gallery and export browser-compatible recipes, offline."""
import argparse
from unpack import unpack
import json
import os
from collections import Counter
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
BUNDLE = SKILL / 'assets/library'
KINDS = ['人像', '穿搭', '动作', '三视图', '体型']
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--library', help='角色库目录，或 bundle')
p.add_argument('--sex', choices=['男','女'])
p.add_argument('--age', type=int, help='实际成年年龄，按年龄段过滤人像和三视图')
p.add_argument('--kind', choices=KINDS)
p.add_argument('--query', default='')
p.add_argument('--limit', type=int, default=8)
p.add_argument('--pick', nargs='+', help='每类最多一个编号')
p.add_argument('--scene', default='')
p.add_argument('--shape', default='')
p.add_argument('--style', choices=['写实摄影','电影剧照','角色三视图'], default='写实摄影')
p.add_argument('--out', type=Path, help='写入一个新配方文件')
p.add_argument('--stats',action='store_true')
args = p.parse_args()
if args.age is not None and args.age < 18:
    p.error('只支持成年角色')
if args.limit < 1 or (args.out and not args.pick):
    p.error('limit 必须为正，导出时请用 --pick 指定素材')
custom = args.library or os.getenv('DABING_LIBRARY')
root = Path(custom).expanduser().resolve() if custom and custom!='bundle' else unpack()
catalog = root/'data/catalog.js'
if not catalog.is_file():
    p.error('找不到 data/catalog.js，请检查路径或使用 --library bundle')
raw = catalog.read_text(encoding='utf8')
if not raw.startswith('const rows='):
    p.error('不支持的索引')
rows = json.JSONDecoder().raw_decode(raw[len('const rows='):])[0]
result_count=len(rows)
rows = [r for r in rows if not r.get('sensitive') and not r.get('online')
        and not (r['k']==0 and ('插画' in str(r.get('媒介','')) or r['id'].startswith('hair-')))]
def eligible(r):
    if args.sex and r['性别']!=args.sex:
        return False
    if args.age and r['k'] in (0,3):
        band = next(b for m,b in [(60,'60 岁及以上'),(45,'45–59 岁'),(35,'35–44 岁'),(25,'25–34 岁'),(18,'18–24 岁')] if args.age>=m)
        if r['ageBand']!=band:
            return False
    return True
def path(r):
    f = (root/r['原图']).resolve()
    if root not in f.parents or not f.is_file():
        p.error('图片不可用 '+r['id'])
    return str(f)
result = dict(index_total=result_count,library=str(root/'index.html'))
if args.pick:
    index = {r['id']:r for r in rows}
    chosen, refs, parts = {}, [], {}
    for key in args.pick:
        r = index.get(key)
        if not r or not eligible(r):
            p.error('编号不存在或不符合筛选条件 '+key)
        k = r['k']
        if k in chosen:
            p.error('重复类别 '+KINDS[k])
        chosen[k] = dict(id=key,v=0)
        refs.append(dict(id=key,file=r['原图']))
        parts[k] = r
    lead = next(parts[k] for k in [0,3,4,1,2] if k in parts)
    age = str(args.age)+' 岁' if args.age else (str(lead['年龄'])+' 岁' if lead.get('年龄') else lead.get('ageBand',''))
    if age=='年龄未标注' or (not args.age and lead['k'] not in (0,3)):
        age=''
    lines = [args.style+'，创作原创成年虚构角色，'+age+lead['性别']+'性。']
    for k in [3,0,4,1,2]:
        if k in parts:
            r=parts[k]
            lines.append(['五官比例与发型','穿搭','动作与重心','角色基础造型','体型比例'][k]+'参考'+' · '.join(filter(None,[r['name'],r.get('角度')]))+'。')
    scene = ('设定年龄为'+str(args.age)+'岁。' if args.age else '')+args.scene
    lines.extend([args.shape,scene,'正面、侧面和背面并排，服装与比例一致。' if args.style=='角色三视图' else '关节自然，单幅完整画面，无拼贴、文字或水印。'])
    prompt='\n'.join(filter(None,lines))
    recipe=dict(chosen=chosen,shape=args.shape,scene=scene,style=args.style,prompt=prompt,references=refs)
    result.update(prompt=prompt,files=[path(r) for r in parts.values()])
    if args.out:
        with args.out.open('x',encoding='utf8') as f:
            json.dump(dict(current=recipe,saved=[],favorites=[]),f,ensure_ascii=False,indent=2)
        result['recipe']=str(args.out.resolve())
else:
    matches=[r for r in rows if eligible(r) and (not args.kind or KINDS[r['k']]==args.kind)
             and all(q.lower() in (r['id']+' '+r['name']+' '+r.get('检索','')).lower() for q in args.query.split())]
    result.update(count=len(matches),categories=Counter(KINDS[r['k']] for r in matches))
    if not args.stats:
        result['items']=[dict(id=r['id'],name=r['name'],sex=r['性别'],age=r['ageBand'] if r['k'] in (0,3) else '通用',file=path(r)) for r in matches[:args.limit]]
print(json.dumps(result,ensure_ascii=False,indent=2))
