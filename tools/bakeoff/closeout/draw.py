import json,glob,os,random,collections
P='/mnt/project-files/bakeoff/stage2/parsed/'
used={'2011-133','2012-099','2012-144','2016-421','2018-421','2021-729','2022-1167','2022-1602','2024-1881'}
types=collections.Counter(); rows=[]
for d in sorted(os.listdir(P)):
    for f in sorted(glob.glob(P+d+'/p*.json')):
        b=json.load(open(f)); c=collections.Counter(x.get('type') for x in b); types.update(c)
        n=int(os.path.basename(f)[1:4])
        rows.append((d,n,c.get('equation',0)+c.get('equation_block',0),c.get('table',0),c.get('algorithm',0)+c.get('code',0)))
print(types.most_common())
new=[r for r in rows if r[0] not in used]
print(len(rows),len(new),len({r[0] for r in new}))
# hard pool: per paper, score = equations + 5*tables + 3*algorithms; take top 3 pages per paper -> pool; draw 20 with max 2 per paper
random.seed(20261215)
pool=[]
for d in sorted({r[0] for r in new}):
    rs=sorted([r for r in new if r[0]==d],key=lambda r:-(r[2]+5*r[3]+3*r[4]))[:3]
    pool+=[r for r in rs if r[2]+5*r[3]+3*r[4]>=5]
random.shuffle(pool); hard=[];cnt=collections.Counter()
for r in pool:
    if cnt[r[0]]<1 and len(hard)<20: hard.append(r);cnt[r[0]]+=1
for r in pool:
    if r not in hard and cnt[r[0]]<2 and len(hard)<20: hard.append(r);cnt[r[0]]+=1
rest=[r for r in new if r not in hard]
ordinary=random.sample(rest,10)
json.dump({'hard':sorted(hard),'ordinary':sorted(ordinary)},open('t1_pages.json','w'))
print('HARD',sorted(hard));print('ORD',sorted(ordinary))
