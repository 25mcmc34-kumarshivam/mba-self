import json,glob,re,os,sys
for f in glob.glob('../MBA CET 2024 Slot 1 Quantitative Aptitude (1)/Topic*/_work/*_set.json'):
    if 'Topic17' in f: continue
    if len(sys.argv) > 1 and not any(a in f for a in sys.argv[1:]): continue
    d=json.load(open(f,encoding='utf-8')); qs=d if isinstance(d,list) else d.get('questions',[])
    for q in qs:
        c=q.get('correct','')
        if re.search(r'\d\.\d', str(c)) and not re.search(r'\.(5|25|75)\b',str(c)): print(os.path.basename(f), q.get('tid'), c, '|', q.get('stem','')[:80])
