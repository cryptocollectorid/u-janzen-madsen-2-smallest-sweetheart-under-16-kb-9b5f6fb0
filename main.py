import json,os,re,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=re.compile(r'[^\W_]+')
def w(s):return W.findall(s)
def nm(s):return [x for x in w(s) if x[0].isupper() and x!='I']
def run(d):
 n=d['name'];h=d['history'];m=d['message'];s={x.lower() for x in w(m) if len(x)>2}
 c=[];v=set();l=''
 for t in h:
  if t[:11]=='companion: ':l=t[11:]
  elif t[:6]=='user: ':
   u=t[6:]
   if s&{x.lower() for x in w(u) if len(x)>2}:
    for x in nm(u):
     if x not in v:v.add(x);c.append(x)
 r=f"{n}, {M[d['mood']]}"
 if c:r+=' '+' '.join(c)
 if len(r)<382:r+=' i am here for you'
 if l and [x.lower() for x in w(r)]==[x.lower() for x in w(l)]:
  if r.endswith(' i am here for you'):r=r[:-18]
  r+=' '+M[d['mood']]
 e=[]
 for x in nm(m):
  if x not in e:e.append(x)
 return {'reply':r,'remember':e}
def go(p,q):
 d=json.load(open(p,encoding='utf-8'))
 open(q,'w',encoding='utf-8').write(json.dumps(run(d))+'\n')
if __name__=='__main__':
 if len(sys.argv)>2:go(sys.argv[1],sys.argv[2])
 elif len(sys.argv)>1:go(sys.argv[1],sys.argv[1]+'.out')
 else:
  a=os.environ.get('MAKEFUN_INPUT_DIR','/input');b=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
  if os.path.isdir(a):
   for f in sorted(os.listdir(a)):
    if f.endswith('.in'):go(a+'/'+f,b+'/'+f[:-3]+'.out')
  else:print(json.dumps(run(json.load(sys.stdin))))
