import gzip,json,sys,collections,os,hashlib
d=json.load(gzip.open(sys.argv[1])); out=sys.argv[2]
os.makedirs(out+'/p',exist_ok=True)
ev=d['events']; evi={e['eventId']:i for i,e in enumerate(ev)}
names={}
for g in d['games']:
    if g.get('userId') and g.get('playerName'): names[g['userId']]=g['playerName']
for e,st in d['standings'].items():
    for r in st:
        if r.get('userId') and r.get('name'): names.setdefault(r['userId'],r['name'])
cnt=collections.Counter(g['userId'] for g in d['games'] if g.get('userId'))
ids=sorted(names, key=lambda u:-cnt[u]); pidx={u:i for i,u in enumerate(ids)}
F=sorted(set(g['faction'] for g in d['games'] if g['faction'])|set(g['opponent'] for g in d['games'] if g['opponent'])); fi={f:i for i,f in enumerate(F)}
R={'WIN':0,'DRAW':1,'LOSS':2}
NS=64
def shard(u): return int(hashlib.md5(u.encode()).hexdigest(),16)%NS
sh=[{} for _ in range(NS)]
for g in d['games']:
    u=g.get('userId')
    if not u or u not in pidx: continue
    o=g.get('oppUserId'); 
    row=[g['date'],evi.get(g['eventId'],-1),fi.get(g['faction'],-1),fi.get(g['opponent'],-1),R[g['result']],g['total'],g['oppTotal'],g['crit'],g['tac'],g['kill'],g.get('primaryMission') or 0,pidx.get(o,-1),g.get('round')]
    sh[shard(u)].setdefault(u,{'g':[],'e':[]})['g'].append(row)
for e,st in d['standings'].items():
    n=len(st)
    for r in st:
        u=r.get('userId')
        if u in pidx: sh[shard(u)].setdefault(u,{'g':[],'e':[]})['e'].append([evi.get(e,-1),r.get('place'),n,fi.get(r.get('faction'),-1)])
for se,v in d.get('seasonItc',{}).items():
    order=sorted(v,key=lambda u:-v[u]); n=len(order)
    for rk,u in enumerate(order,1):
        if u in pidx: sh[shard(u)].setdefault(u,{'g':[],'e':[]}).setdefault('i',{})[se]=[round(v[u],1),rk,n]
for i,s in enumerate(sh):
    json.dump(s,open(f'{out}/p/{i}.json','w'),separators=(',',':'))
json.dump({'shardOf':[shard(u) for u in ids],'updated':max(g['date'] for g in d['games']),'shards':NS,'f':F,'p':[[u,names[u],cnt[u]] for u in ids],
  'e':[[e['name'],e.get('startDate') or e['date'],e.get('country') or '',e.get('players')] for e in ev]},open(out+'/players.json','w'),separators=(',',':'))
