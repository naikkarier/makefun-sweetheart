import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[*dict.fromkeys(w for w in W(s)if w!='I'and w[0].isupper())]
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 n,g,H,m=json.load(open(I+'/'+f,'rb')).values()
 mw={w.lower()for w in W(m)if len(w)>2}
 R=[]
 for h in H:
  l=h[6:]
  if h[:6]=='user: 'and mw&{w.lower()for w in W(l)if len(w)>2}:R+=N(l)
 r=' '.join([n,'yay hug nap safe vent hype visit game'.split()['hstxgelb'.index(g[2]if g[0]=='a'else g[0])]]+R)
 C=[h[11:]for h in H if h[:11]=='companion: ']
 if C and[*map(str.lower,W(r))]==[*map(str.lower,W(C[-1]))]:r+=' a'
 open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':N(m)})+'\n')
