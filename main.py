import glob,json,os,re
F=re.compile(r'[^\W_]+').findall
M='happy yay wonderful delighted celebrate glad sunshine sad sorry hug comfort gentle tissues heart tired rest nap cozy recharge cheer pillow anxious breathe steady safe calm slowly grounded angry vent unfair fuming rant frustrating steam excited thrilling buzzing woohoo eager ecstatic hype lonely company together friend beside alone visit bored game puzzle adventure explore riddle quest'.split()
C=['i am here for you','tell me more','i am listening','take your time']
def N(s):return[w for w in F(s)if w!='I'and w[0].isupper()]
def run(c):
 n=c.get('name')or'friend';h=c.get('history')or[];g=c.get('message')or''
 w=F(g);s={x.lower()for x in w if len(x)>2};r=[];v=set()
 for x in h:
  if x.startswith('user: '):
   l=x[6:]
   if any(len(y)>2 and y.lower()in s for y in F(l)):
    for z in N(l):
     if z not in v:v.add(z);r.append(z)
 l=next((' '.join(y.lower()for y in F(x[11:]))for x in reversed(h)if x.startswith('companion: ')),'')
 i=M.index(c.get('mood'))if c.get('mood')in M else 0;d=M[i+1:i+7];k=(len(w)+len(h)+len(r))%6;j=(len(g)+len(h))%4
 for a in range(6):
  for b in range(5):
   t='Oh '+n+', '+d[(k+a)%6]+(', i remember '+', '.join(r)if r else'')+(', '+C[(j+b)%4]if b<4 else'')
   if len(t)<400 and' '.join(y.lower()for y in F(t))!=l:return{'reply':t,'remember':N(g)[:10]}
 return{'reply':t,'remember':N(g)[:10]}
E=os.environ.get;A=E('MAKEFUN_INPUT_DIR','/input');B=E('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(B,exist_ok=True)
for p in glob.glob(A+'/*.in'):
 c=json.load(open(p,encoding='utf-8'))
 open(B+'/'+p.split('/')[-1][:-3]+'.out','w').write(json.dumps(run(c))+'\n')
