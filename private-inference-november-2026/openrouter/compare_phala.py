# Compare @PhalaNetwork "past 24 hours" token posts with OpenRouter's daily tokens to Phala,
# time-weighting the two UTC days that each trailing 24h window spans.
import csv, datetime as dt
r = {x['date']: int(x['phala']) for x in csv.DictReader(open('daily_by_provider.csv'))}
print('posted_utc            phala_self_B  openrouter_B  OR/self')
for line in open('phala_x_posts.tsv'):
    ts, tid, b, _ = line.rstrip('\n').split('\t')
    t = dt.datetime.fromisoformat(ts); f = (t.hour*60 + t.minute)/1440
    d0, d1 = (t.date()-dt.timedelta(1)).isoformat(), t.date().isoformat()
    if d0 not in r: continue
    orb = ((1-f)*r[d0] + f*r[d1])/1e9
    print(f'{ts}  {float(b):10.2f}  {orb:10.1f}  {orb/float(b):6.2f}   x.com/PhalaNetwork/status/{tid}')
