import json, sys, re
BASE = '/home/claude/vampir_src/repo_ref/work/translation'
prefix = sys.argv[2] if len(sys.argv) > 2 else 'M2_C_M2_STC'
txt = open(sys.argv[1], encoding='utf-8').read()
parts = re.split(r'^##(\w+)\n', txt, flags=re.M)
ok = True
for k, body in zip(parts[1::2], parts[2::2]):
    lines = body.split('\n')
    if lines and lines[-1] == '':
        lines = lines[:-1]
    en = json.load(open(f'{BASE}/en/done/{prefix}_{k}.en.json', encoding='utf-8'))
    if len(lines) != len(en):
        print('MISMATCH', k, len(lines), len(en)); ok = False; continue
    json.dump([{'id': e['id'], 'es': s} for e, s in zip(en, lines)],
              open(f'{BASE}/es/done/{prefix}_{k}.es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', k, len(lines))
sys.exit(0 if ok else 1)
