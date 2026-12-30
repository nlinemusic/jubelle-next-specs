import json,subprocess,sys,glob,os
sess=sys.argv[1]
for p in sorted(glob.glob('src/model/**/PROVENANCE.json',recursive=True)+glob.glob('tests/model/**/PROVENANCE.json',recursive=True)):
    d=json.load(open(p)); dirn=os.path.dirname(p)
    out=subprocess.run(['git','log','--format=%H %cs %(trailers:key=Jubelle-Session,valueonly)','--',dirn],capture_output=True,text=True).stdout
    cs=[l.split() for l in out.splitlines() if l.strip().endswith(sess)]
    if not cs or any(h['session']==sess for h in d['history']): continue
    h=dict(d['history'][-1]); h.update(session=sess,env='ENV-I',role='author',commits=[c[0] for c in reversed(cs)],dates={'first':min(c[1] for c in cs),'last':max(c[1] for c in cs)},ai_involvement='ai-authored',
      human_contribution="Recorded by the coordinator (SPEC-906-R-25): this session edited this unit's files under its task grant; see tasks/REVIEWED.md.",spec_pins_used=['SPEC-001@0.5','SPEC-002@0.4'])
    d['history'].append(h); json.dump(d,open(p,'w'),indent=2); open(p,'a').write('\n'); print('added',p,len(cs))
