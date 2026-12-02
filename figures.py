import csv,json,html
from pathlib import Path
p=Path(__file__).parent;s=json.loads((p/'summary.json').read_text()); rows=list(csv.DictReader((p/'births.csv').open()))
def text(x,y,t,size=16,col='#273746',bold=False):
 return f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" fill="{col}" font-weight="{700 if bold else 400}">{html.escape(str(t))}</text>'
def save(name,parts,h):
 (p/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}"><rect width="100%" height="100%" fill="white"/>'+''.join(parts)+'</svg>')
a=[text(30,38,'Hong Kong monthly births',27,bold=True),text(30,66,'Historical comparison and conditional forecast  |  births per month')]
r=[v for v in rows if v['month']>='2023-01'];x=lambda i:76+i*875/(len(r)-1);y=lambda n:350-(n-1800)*.103
for n in range(2000,4500,500):
 a += [f'<path d="M76 {y(n)}h875" stroke="#ddd"/>',text(20,y(n)+5,n,14)]
for i,v in enumerate(r):
 if v['month'].endswith('01'): a.append(text(x(i)-10,380,v['month'][:4],14))
for k,c,dash in [('observed','#303d4a',''),('without_2023_benchmark','#3e78ab','6 4'),('2026_scenario','#da8233',''),('continued_2023','#247d71','5 4')]:
 pts=' '.join(f'{x(i):.1f},{y(float(v[k])):.1f}' for i,v in enumerate(r) if v[k]);a.append(f'<polyline points="{pts}" stroke="{c}" fill="none" stroke-width="3" stroke-dasharray="{dash}"/>')
for xx,l,c in [(45,'Observed','#303d4a'),(210,'Without 2023 package','#3e78ab'),(470,'Continue 2023 terms','#247d71'),(740,'2026 bonus scenario','#da8233')]: a.append(text(xx,420,l,15,c,True))
a.append(text(30,460,'2027 totals: continued terms 27,873  |  updated bonus scenario 28,047  |  assumed difference +174',17,bold=True));save('births',a,485)
# Sankey ribbons use one shared vertical scale; only annual flows are drawn.
scale=.0029; a=[text(30,40,'Hong Kong population change in 2027',27,bold=True),text(30,70,'Conditional scenario  |  ribbon width represents people per year')]
def ribbon(x,y,X,Y,n,c):
 h=n*scale;m=(x+X)/2
 return f'<path d="M{x} {y} C{m} {y} {m} {Y} {X} {Y} v{h} C{m} {Y+h} {m} {y+h} {x} {y+h} Z" fill="{c}" opacity=".8"/>'
b=s['base'];d=s['delta'];m=s['migration']; deaths=s['deaths'];g=b+d+m-deaths
a+= [ribbon(210,135,480,130,b,'#6b9bc3'),ribbon(210,255,480,130+b*scale,d,'#e37722'),ribbon(210,310,480,130+(b+d)*scale,m,'#68a497'),ribbon(480,130,795,140,deaths,'#aaa6a3'),ribbon(480,130+deaths*scale,795,345,g,'#497f75')]
for xx,yy,l in [(24,157,'Baseline births'),(24,181,f'{b:,}'),(24,249,'Additional births'),(24,273,f'+{d:,} (scenario)'),(24,352,'Net migration'),(24,377,f'+{m:,}'),(808,196,'Deaths'),(808,220,f'{deaths:,}'),(808,365,'Net growth'),(808,389,f'+{g:,}')]:a.append(text(xx,yy,l,17))
a+= [text(30,470,f"Projected population: {s['opening']:,} at start of 2027 → {s['end']:,} at year end",20,bold=True),text(30,503,'Deaths and net migration held at their mid-2025 to mid-2026 annual levels in both scenarios.',15)]
save('population',a,535)
