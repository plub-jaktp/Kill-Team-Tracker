import gzip,json,sys,collections
d=json.load(gzip.open(sys.argv[1]))
ev={e['eventId']:e for e in d['events']}
seasons=d['config']['seasons']
def season_of(g):
    e=ev.get(g['eventId'])
    if e and e.get('season'): return e['season']
    for s in seasons:
        if g['date']>=s['start'] and (not s['end'] or g['date']<s['end']): return s['season']
PM={1:'crit',2:'kill',3:'tac'}
R={'WIN':0,'DRAW':1,'LOSS':2}
out={'updated':max(g['date'] for g in d['games']),'seasons':{}}
groups=collections.defaultdict(list)
for g in d['games']:
    s=season_of(g); groups[s].append(g); groups['all'].append(g)
for s,G in groups.items():
    F={};M={}
    evs=set()
    for g in G:
        f,o=g['faction'],g['opponent']
        if not f or not o: continue
        evs.add(g['eventId'])
        if f==o: continue
        r=R[g['result']]
        x=F.setdefault(f,{'r':[0,0,0],'s':[0,0,0,0],'p':{'crit':[0,0,0],'tac':[0,0,0],'kill':[0,0,0]}})
        x['r'][r]+=1
        x['s'][0]+=g['total'] or 0;x['s'][1]+=g['crit'] or 0;x['s'][2]+=g['tac'] or 0;x['s'][3]+=g['kill'] or 0
        pm=PM.get(g.get('primaryMission'))
        if pm: x['p'][pm][r]+=1
        M.setdefault(f,{}).setdefault(o,[0,0,0])[r]+=1
    for f,x in F.items():
        n=sum(x['r']); x['s']=[round(v/n,1) for v in x['s']]
    out['seasons'][s]={'games':len(G)//2,'events':len(evs),'f':F,'m':M}
json.dump(out,open(sys.argv[2],'w'),separators=(',',':'))
