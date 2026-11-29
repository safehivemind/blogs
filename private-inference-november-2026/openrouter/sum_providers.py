# Parse per-provider daily token series from OpenRouter provider pages and sum across providers.
import json, re, sys, glob, os, csv
pat = re.compile(r'\{"x":"(\d{4}-\d\d-\d\d) 00:00:00","ys":(\{[^{}]*\})\}')
daily = {}
for f in sorted(glob.glob('raw/providers/*.html')):
    slug = os.path.basename(f)[:-5]
    t = open(f).read().replace('\\"', '"')
    series = {}
    for d, ys in pat.findall(t):
        series[d] = sum(json.loads(ys).values())
    daily[slug] = series
dates = sorted({d for s in daily.values() for d in s})
tee = ['phala', 'near-ai', 'chutes', 'darkbloom']
with open('daily_by_provider.csv', 'w') as fh:
    w = csv.writer(fh); w.writerow(['date', 'total_all_providers', 'tee4'] + sorted(daily))
    for d in dates:
        w.writerow([d, sum(s.get(d, 0) for s in daily.values()), sum(daily[p].get(d, 0) for p in tee)] + [daily[p].get(d, 0) for p in sorted(daily)])
def avg(slugs, a, b):
    ds = [d for d in dates if a <= d <= b]
    return sum(sum(daily[p].get(d, 0) for p in slugs) for d in ds) / len(ds), len(ds)
print('providers with series:', sum(1 for s in daily.values() if s), 'of', len(daily), 'date range', dates[0], dates[-1])
for a, b in [('2026-10-01','2026-10-20'),('2026-10-21','2026-11-01'),('2026-11-02','2026-11-10'),('2026-11-08','2026-11-10'),('2026-10-01','2026-11-15'),('2026-11-11','2026-11-20'),('2026-11-21','2026-11-27')]:
    tot, n = avg(list(daily), a, b); t4, _ = avg(tee, a, b); ph, _ = avg(['phala'], a, b)
    print(f'{a}..{b} n={n} total={tot/1e9:,.0f}B tee4={t4/1e9:.1f}B share={100*t4/tot:.2f}% phala={ph/1e9:.1f}B ({100*ph/tot:.2f}%)')
top = sorted(daily, key=lambda p: -sum(v for d, v in daily[p].items() if '2026-10-01' <= d <= '2026-11-15'))[:12]
print('top providers Oct1-Nov15 avg B/day:', [(p, round(avg([p], '2026-10-01', '2026-11-15')[0]/1e9)) for p in top])
