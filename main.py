import json,os,re
Z='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
W=lambda s:re.findall(r'[^\W_]+',s)
A=lambda u:[x for x in u if x!='I' and x[0].isupper()]
os.makedirs('/output',exist_ok=True)
for f in os.listdir('/input'):
 d=json.load(open(f'/input/{f}'));h=d['history'];m=d['message']
 w={x.lower() for x in W(m) if x[2:]}
 r=[]
 for l in h:
  if l[:6]=='user: ':
   u=W(l[6:])
   if any(x[2:] and x.lower() in w for x in u):r+=[n for n in A(u) if n not in r]
 t=[d['name'],Z[Z.index(d['mood'])+1]]+r
 c=[l[11:] for l in h if l[:11]=='companion: ']
 s=' '.join(t)
 if c and [x.lower() for x in W(s)]==[x.lower() for x in W(c[-1])]:s+=' again'
 n=list(dict.fromkeys(A(W(m))))
 open(f'/output/{f[:-3]}.out','w').write(json.dumps({'reply':s,'remember':[' '.join(n)][:bool(n)]})+'\n')
