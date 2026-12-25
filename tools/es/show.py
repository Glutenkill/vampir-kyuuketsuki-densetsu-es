import json,sys
for k in sys.argv[1:]:
  d=json.load(open(f'en/done/M2_C_M2_STC_{k}.en.json',encoding='utf-8'))
  print('##',k,len(d))
  for i,r in enumerate(d): print(i,'|',repr(r['en'])[1:-1])
