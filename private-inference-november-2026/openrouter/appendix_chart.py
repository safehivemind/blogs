import csv,datetime as dt,statistics
rows=list(csv.DictReader(open('daily_by_provider.csv')))
rows=[r for r in rows if '2026-10-01'<=r['date']<='2026-11-27']
ser={'venice':('Venice (no attestation)','#8f9b96'),'phala':('Phala','#c2410c'),'near-ai':('NEAR AI','#2f6e57'),'darkbloom':('Darkbloom','#6d5bd0'),'chutes':('Chutes','#1f6fb2')}
dates=[r['date'] for r in rows]
def roll(k):
    v=[float(r[k] or 0)/1e9 for r in rows]; return v
data={k:roll(k) for k in ser}
W,H,L,R,T,B=680,300,46,150,20,40
ymax=150
x=lambda i: L+i*(W-L-R)/(len(rows)-1)
y=lambda v: T+(H-T-B)*(1-min(v,ymax)/ymax)
DASH='stroke-dasharray="4 3"'
s=['<svg viewBox="0 0 %d %d" role="img" aria-label="Daily OpenRouter tokens, daily, October to November 2026: Phala falls to zero on 11 November; NEAR AI, Chutes and Darkbloom continue; Venice, with no attestation on this channel, carries more than all of them." style="max-width:100%%;height:auto;font-family:Inter,system-ui,sans-serif">'%(W,H)]
for g in (0,50,100,150):
    s.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="currentColor" stroke-opacity="0.12"/><text x="%d" y="%.1f" font-size="12" text-anchor="end" fill="currentColor" opacity="0.6">%dB</text>'%(L,W-R,y(g),y(g),L-6,y(g)+4,g))
for d in ('2026-10-01','2026-10-15','2026-11-01','2026-11-15'):
    i=dates.index(d); s.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="currentColor" opacity="0.6">%s</text>'%(x(i),H-B+18,dt.date.fromisoformat(d).strftime('%-d %b')))
i11=dates.index('2026-11-11')
s.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="#c2410c" %s stroke-opacity="0.6"/><text x="%.1f" y="%d" font-size="12" text-anchor="end" fill="#c2410c">Phala removed, 11 Nov</text>'%(x(i11),x(i11),T,H-B,DASH,x(i11)-5,T+12))
for k,(lab,col) in ser.items():
    pts=' '.join('%.1f,%.1f'%(x(i),y(v)) for i,v in enumerate(data[k]))
    s.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" %s/>'%(pts,col,'1.6' if k=='venice' else '2.2',DASH if k=='venice' else ''))
ends=sorted([(y(data[k][-1]),k) for k in ser]); last=-99; ly={}
for yy,k in ends: yy=max(yy,last+15); ly[k]=yy; last=yy
for k,(lab,col) in ser.items(): s.append('<text x="%d" y="%.1f" font-size="12" fill="%s">%s</text>'%(W-R+6,ly[k]+4,col,lab))
s.append('</svg>')
open('appendix-chart.html','w').write('<figure>'+''.join(s)+'<figcaption>Daily tokens each provider served through OpenRouter, as reported daily, read from OpenRouter\'s provider pages on 28 November 2026. Venice, dashed, is for scale: nothing it serves on OpenRouter is attested.</figcaption></figure>')
print({k:round(data[k][-1],1) for k in data})
