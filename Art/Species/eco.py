"""eco.py - loads what each creature eats, how it groups, its young and its exact floors.
load() -> {name: dict(kind, region, floors=[..], diet, food, group, young)}"""
import re
SP='/home/claude/species/'; DIET=dict(P='Plants',M='Meat',B='Plants and meat',O='Neither')
RNG=dict(CA='1-10,11-20,41-50',ME='1-10',WA='51-60',BI='41-50',SE='11-20',CB='61-70',SO='71-80',ST='31-40',OC='21-30,31-40',EA='81-90',MS='81-90',NA='21-30',HA='71-80',JP='91-100')
def load():
    d={}
    for f in ('dragons','land','marine','air','plants'):
        reg='';names=[]
        for l in open(SP+f+'.txt').read().split('\n'):
            if l.startswith('@'): reg=l[1:3]; continue
            q=l.split('|')
            if len(q)<4: continue
            if len(q[0])==2 and q[0] in RNG: reg=q[0]; q=q[1:]
            names.append((q[0],reg,l))
        if f=='plants':
            fl=[int(x) for l in open(SP+'eco/plants_floors.txt') for x in l.split()[1:]]
            for (n,r,l),x in zip(names,fl): d[n]=dict(kind=f,region=r,floors=[x])
            continue
        for (n,r,l),e in zip(names,open(SP+'eco/'+f+'.txt').read().strip().split('\n')):
            p,fl,di,food,g,y=e.split('|'); assert n.startswith(p),(n,p)
            fl=[int(x) for x in fl.split(',')] if fl else [int(re.search(r'Floor (\d+)',l).group(1))]
            d[n]=dict(kind=f,region=r,floors=sorted(fl),diet=DIET[di],food=food,group=g,young=y)
    return d
if __name__=='__main__':
    import collections
    d=load(); print(len(d))
    for n,s in d.items():
        ok=[range(int(a.split('-')[0]),int(a.split('-')[1])+1) for a in RNG[s['region']].split(',')]
        for x in s['floors']:
            if not any(x in r for r in ok): print('OUT',n,s['region'],x)
        if s['kind']=='dragons':
            pass
    c=collections.Counter(x for s in d.values() for x in s['floors']); print('empty floors',[x for x in range(1,101) if not c[x]]); print('busiest',c.most_common(6))
    print(collections.Counter(s.get('diet') for s in d.values()))
    W=[n for n,s in d.items() if s['kind']=='dragons' and 'Floor' not in [l for l in open(SP+'dragons.txt') if ('|'+n+'|') in l][0] and 0]
    y=collections.Counter(s.get('young') for s in d.values()); print([k for k,v in y.items() if v>1 and k])
