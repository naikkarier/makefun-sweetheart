import os,re,json
w=lambda n:re.findall(r'\w+',n)
d=lambda n:[v.lower()for v in w(n)]
n=lambda n:{v.lower()for v in w(n)if v[2:]}
r=lambda n:[*{v:v for v in w(n)if v[0].isupper()and v!='I'}]
for s in os.listdir('/input'):
 a,e,t,p=json.load(open('/input/'+s,'rb')).values();l,c,i=[],[],n(p)
 for v in t:
  if v<'f':c=d(v[11:])
  elif i&n(v[6:]):l+=r(v[6:])
 b=' '.join([a,'game safe vent yay nap hug visit hype'.split()['bxghtsle'.find(e[2*(e<'b')])]]+l);b+=' a'*(d(b)==c)
 open('/output/'+s[:-3]+'.out','w').write(json.dumps(dict(reply=b,remember=r(p)))+'\n')