cd /home/claude/vampir_src/repo_ref
rm -rf /tmp/trs && mkdir -p /tmp/trs/done /tmp/trs/fixes && cp -r work/translation/en/rows /tmp/trs/
python3 - <<'P'
import json,glob,os
for p in glob.glob('work/translation/en/done/*.en.json'):
  n=os.path.basename(p)[:-8]; q=f'work/translation/es/done/{n}.es.json'
  en=json.load(open(p))
  es={r['id']:r['es'] for r in json.load(open(q))} if os.path.exists(q) else {}
  out=[{'id':r['id'],'en':es.get(r['id'],r['en'])} for r in en]
  json.dump(out,open(f'/tmp/trs/done/{n}.en.json','w'),ensure_ascii=False)
P
cd tools; for m in M0 M1 M2; do python3 _probs.py $m > /tmp/p_$m.txt; echo $m $(grep -c '^##' /tmp/p_$m.txt); done
