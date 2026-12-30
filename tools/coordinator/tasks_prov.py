import json,subprocess,sys
repo=sys.argv[1]
commits=subprocess.run(['git','-C',repo,'log','--format=%H','--','tasks'],capture_output=True,text=True).stdout.split()
dates=subprocess.run(['git','-C',repo,'log','--format=%cs','--','tasks'],capture_output=True,text=True).stdout.split()
rec={"schema":"1.0","unit":"U-process-tasks","kind":"process","title":"Coordinator task records: task files, ledger of reviewed commits, launch log, launch preamble",
"scope":{"dir":"tasks","include":["**"],"exclude":[]},"implements":[],"licence":"LicenseRef-JubelleNext-Proprietary","references":[],
"history":[{"session":"coordinator","env":"ENV-C2","role":"author","commits":commits,"dates":{"first":min(dates),"last":max(dates)},
"ai_involvement":"ai-authored","human_contribution":"Owner decisions OD-908 to OD-916 govern these records; the coordinator writes them (process documents only, CLEANROOM.md section 3).","spec_pins_used":[]}],
"notes":"Process record added 15 Dec 2026 by the coordinator. Some coordinator commits touching tasks/ carry a `Jubelle-Session: coordinator` line, so PV-01's pre-baseline exemption no longer applied; this record covers tasks/ explicitly (SPEC-906-R-01, R-24). These files are coordinator process records, not ENV-I work. Later coordinator commits to tasks/ are recorded by the coordinator (SPEC-906-R-25)."}
open(repo+'/tasks/PROVENANCE.json','w').write(json.dumps(rec,indent=2)+"\n")
