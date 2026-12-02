"""Run from the project root: python3 model.py."""
import calendar,csv,json,math,statistics
from pathlib import Path
out=Path(__file__).parent
data=out / 'data'
d={int(r['period'][:4])*12+int(r['period'][4:])-1:int(r['figure']) for r in json.loads((data/'115-01012A_monthly_total.json').read_text()) if int(r['period'])>=201901}
def key(year,month): return year*12+month-1
def label(t): return f'{t//12:04}-{t%12+1:02}'
def fit(cut):
    start=key(2019,1)
    # Seasonal naive level with a damped annual log trend estimated from all training years.
    slope=statistics.median(math.log(d[t]/d[t-12])/12 for t in range(start+12,cut+1))
    def forecast(t):
        anchor=cut-(cut-t)%12
        return d[anchor]*math.exp(slope*sum(.90**i for i in range(t-anchor)))
    return forecast
old=fit(key(2023,9)); last=key(2026,8); new=fit(last)
# First two complete years of conception-exposed births following Oct 2023.
hist=range(key(2024,8),key(2026,7)+1)
ratio=sum(d[t] for t in hist)/sum(old(t) for t in hist)-1
rows=[]
for t in range(key(2019,1),key(2027,12)+1):
    base=new(t) if t>last else None
    # Full-month conception response begins July 2027; multiplier combines
    # eligible-birth share, causal attribution and transferability (assumed).
    shift=base*ratio*.50*.25 if base is not None and t>=key(2027,7) else 0
    rows.append([label(t),d.get(t),old(t) if key(2023,9)<t<=last else None,base,base+shift if base is not None else None,shift if base is not None else None])
with (out/'births.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['month','observed','without_2023_benchmark','continued_2023','2026_scenario','increment']);w.writerows(rows)
y=[r for r in rows if r[0].startswith('2027')]
base=round(sum(r[3] for r in y)); delta=round(sum(r[5] for r in y))
# Reconcile mid-2026 to end-2027 using July/Aug observed and thereafter forecast.
bridge=round(sum(d[t] if t<=last else new(t) for t in range(key(2026,7),key(2027,1))))
opening=7518300+bridge+19900-25050
err=[abs(fit(t)(t+h)-d[t+h])/d[t+h] for t in [key(2021,9),key(2022,9)] for h in range(1,13)]
summary=dict(observed=sum(d[t] for t in hist),benchmark=round(sum(old(t) for t in hist)),gap=round(sum(d[t]-old(t) for t in hist)),ratio=ratio,base=base,delta=delta,with_update=base+delta,opening=opening,deaths=50100,migration=39800,end=opening+base+delta+39800-50100,backtest_MAPE=statistics.mean(err),bridge_births=bridge)
(out/'summary.json').write_text(json.dumps(summary,indent=2));print(summary)
