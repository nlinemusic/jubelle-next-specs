"""Coordinator tool: build provenance/specs.json (SPEC-906-R-28) from the git history of specs/approved/ on main."""
import subprocess, hashlib, re, json, sys
repo = sys.argv[1]; ref = sys.argv[2] if len(sys.argv) > 2 else 'main'
def git(*a): return subprocess.run(['git','-C',repo,*a],capture_output=True,check=True).stdout
commits = git('log','--reverse','--format=%H %cs',ref,'--','specs/approved').decode().split('\n')
pins = {}; order=[]
def vkey(v): return tuple(int(x) for x in v.split('.'))
def reviewed(t, ver):
    rows=[]
    for l in t.split('\n'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)>=4 and re.match(r'^[0-9]+\.[0-9]+',c[0]): rows.append((c[0],c[2]))
    best=None
    for v,a in rows:
        vv=re.match(r'[0-9]+\.[0-9]+',v).group(0)
        if vkey(vv)<=vkey(ver) and re.search(r'[Rr]eview',a): best=(vv,a)
    if not best: return {'version':ver,'review':'no review session recorded in the change log','revisions_since':[]}
    since=[{'session':a[:120],'change_log':v} for v,a in rows if vkey(re.match(r'[0-9]+\.[0-9]+',v).group(0))>vkey(best[0]) and vkey(re.match(r'[0-9]+\.[0-9]+',v).group(0))<=vkey(ver) or (v!=best[0] and v.startswith(best[0]) and 'review' not in a.lower() and vkey(best[0])==vkey(ver))]
    return {'version':best[0],'review':best[1][:160],'revisions_since':since}
def provrow(c,path):
    try: t=git('show',f'{c}:PROVENANCE.md').decode()
    except Exception: return None
    for l in t.split('\n'):
        if l.startswith(f'| `{path}`'): return l
    return None
for line in filter(None,commits):
    c, date = line.split()
    for path in git('ls-tree','--name-only',c,'specs/approved/').decode().split():
        if not path.endswith('.md'): continue
        data = git('show',f'{c}:{path}'); h = hashlib.sha256(data).hexdigest()
        t = data.decode('utf-8','replace')
        m = re.search(r'^\| Version \| ([0-9.]+)',t,re.M); s = re.search(r'^\| Status \| ([^|]+)\|',t,re.M)
        tm = re.search(r'^# (.+)$',t,re.M)
        sid = re.match(r'specs/approved/(SPEC-\d{3})',path).group(1)
        st = 'Approved (owner)' if 'Approved (owner)' in s.group(1) else 'Reviewed (agent)'
        key=(sid,m.group(1),h)
        if key not in pins:
            pins[key]={'id':sid,'version':m.group(1),'title':tm.group(1).strip() if tm else sid,'file':path,'sha256':h,'status':st,
                       'status_history':[{'status':st,'date':date,'record':f'copied in {c[:7]}'}],'copied_in':c}
            pins[key]['source']={'repository':'nlinemusic/jubelle-next-specs','commit':'unknown','path':path.replace('specs/approved/','specs/')}
            pins[key]['copied_by']='ENV-C (coordinator)'
            pins[key]['superseded_by']=None
            pins[key]['reviewed_version']=reviewed(t, m.group(1))
            src=re.search(r'jubelle-next-specs (?:commit )?([0-9a-f]{7,40})', provrow(c, path) or '')
            if src: pins[key]['source']['commit']=src.group(1)
            order.append(key)
# mark superseded
newest={}
for k in order: newest[(k[0],k[1])]=k
cur={}
for k in order: cur[k[0]]=k
for k in order:
    if cur[k[0]]!=k:
        pins[k]['superseded_by']=pins[cur[k[0]]]['version']; pins[k]['status']='Superseded'
dups={}
for k in order: dups.setdefault((k[0],k[1]),[]).append(k)
for kv,ks in dups.items():
    if len(ks)>1: print('DUP',kv,[x[2][:8] for x in ks],file=sys.stderr)
json.dump({'schema':'1.0','baseline_commit':None,'pins':[pins[k] for k in order]},sys.stdout,indent=2,ensure_ascii=False); print()
