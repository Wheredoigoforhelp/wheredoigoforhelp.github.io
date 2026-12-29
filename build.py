"""Builds index.html from listings.json. Run: python3 build.py"""
import json,html,datetime,math
L=json.load(open('listings.json'));e=html.escape
C=[('crisis','In crisis','Someone to talk to right now','M4 13a8 8 0 0 1 16 0M4 13v4a2 2 0 0 0 4 0v-3a2 2 0 0 0-4 0M20 13v4a2 2 0 0 1-4 0v-3a2 2 0 0 1 4 0M18 19c0 2-2 2-5 2'),
('abuse','Leaving abuse','Safe shelter and support','M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6zM9 12l2 2 4-4'),
('shelter','A place to stay','Shelters, warming centres, housing','M3 12l9-8 9 8M6 10v10h12V10M10 20v-6h4v6'),
('food','Food','Food banks and meals','M4 11h16a8 8 0 0 1-16 0zM8 7c0-2 2-2 2-4M13 7c0-2 2-2 2-4M8 20h8'),
('money','Money and bills','Income, rent, benefits, taxes','M3 6h18v12H3zM12 9.500a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5M6 12h.01M18 12h.01'),
('mental','Mental health','Counselling and support','M12 20s-8-4.500-8-10.500A4.500 4.500 0 0 1 12 7a4.500 4.500 0 0 1 8 2.500C20 15.500 12 20 12 20z'),
('addiction','Addiction','Treatment, detox, naloxone','M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7M5.700 5.700l3.800 3.800M14.500 14.500l3.800 3.800M18.300 5.700l-3.800 3.800M9.500 14.500l-3.800 3.800'),
('grief','Grief and loss','After a death','M12 21V11M12 11c-4 0-6-2.500-6-7 2.500 0 4 .8 6 3 2-2.200 3.500-3 6-3 0 4.500-2 7-6 7M12 18c-2.500 0-4.500-1-5-3.500M12 18c2.500 0 4.500-1 5-3.500'),
('groups','Support groups','People who have been there','M8 5a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5M16 5a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5M3 19c0-3.500 2-6 5-6s5 2.500 5 6M13.500 13.700c.7-.5 1.500-.7 2.500-.7 3 0 5 2.500 5 6'),
('health','Health care','Nurses, clinics, dental','M9 3h6v6h6v6h-6v6H9v-6H3V9h6z'),
('legal','Legal help','Tenant rights, family law, appeals','M12 3v18M7 21h10M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z'),
('report','Report a crime','Hate, tips, scams','M4 10v4h3l8 5V5l-8 5zM18.500 9a4.500 4.500 0 0 1 0 6M8 14.500l1.500 5'),
('youth','Kids and youth','Help for young people','M12 3l2.700 5.600 6.300.900-4.500 4.300 1 6.200-5.500-3-5.500 3 1-6.200L3 9.500l6.300-.900z'),
('seniors','Seniors','Meals, rides, company, safety','M7 21V8a4 4 0 0 1 8 0v1M16 13a3 3 0 1 0 0 6 3 3 0 0 0 0-6'),
('newcomers','Newcomers','Settling in Durham','M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18')]
T=['Ajax','Brock','Clarington','Oshawa','Pickering','Scugog','Uxbridge','Whitby']
ico=lambda d:f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
def phone(p,name):
    if p.startswith('text:'):
        x=p.split(':');n=x[1];w=x[2] if len(x)>2 else ''
        return f'<a class="call txt" href="sms:{n}">Text {w+" to " if w else ""}{x[3] if len(x)>3 else n}</a>'
    n,_,x=p.partition(':');d=n.replace('-','')
    return f'<a class="call" href="tel:{"+1" if len(d)==10 else "+" if len(d)==11 else ""}{d}{","+x if x else ""}">Call {n}{" ext. "+x if x else ""}</a>'
def date(s): 
    d=datetime.date.fromisoformat(s);return f'{d:%B} {d.day}, {d.year}'
def card(l):
    meta=''.join(f'<li>{e(x)}</li>' for x in ([l['town']] if l['town']!='All Durham' else ['All of Durham'])+([l['hours']] if l['hours'] else []))
    web=f'<a class="web" href="{e(l["website"])}" rel="noopener">Website</a>' if l['website'] else ''
    return f'''<li class="card" data-town="{e(l['town'])}" data-day="{int(l['open24'])}"><h3>{e(l['name'])}</h3><p>{e(l['what'])}</p><ul class="meta">{meta}</ul><div class="acts">{''.join(phone(p,l['name']) for p in l['phones'])}{web}</div><p class="src">Checked {date(l['checked'])} against <a href="{e(l['source_url'])}" rel="noopener">{e(l['source'])}</a></p></li>'''
secs=''
for k,n,s,d in C:
    own=[l for l in L if l['category']==k];also=[l for l in L if k in l['also']]
    more=''
    if also:
        ids={c[0]:c[1] for c in C}
        more='<p class="also">See also: '+', '.join(f'<a href="#{l["category"]}">{e(l["name"])}</a>' for l in also)+'</p>'
    note='<p class="note">If someone may check your phone, use a friend\'s phone or a library computer. The Leave button at the top takes you to a weather page, but it does not erase your browser history.</p>' if k=='abuse' else ''
    secs+=f'<section class="sec" id="{k}"><h2>{ico(d)}{n}</h2>{note}<ul class="cards">{"".join(map(card,own))}</ul>{more}</section>\n'
nav=''.join(f'<a href="#{k}">{ico(d)}<b>{n}</b><span>{s}</span></a>' for k,n,s,d in C)
# row of people holding hands
cols=['var(--wine)','#fff','var(--sun)','var(--wine)','#ffd3cd','#fff']
hs=[1,.93,1.05,.66,1,.9,1.08,.97,.62,1.02,.92,1.06,.7,1,.95,1.04]
P='';gap=86;base=214
for i,h in enumerate(hs):
    x=50+i*gap;c=cols[i%6];y=lambda v:round(base-v*h,1);hand=base-84
    for s in(-1,1): P+=f'<path d="M{x+s*14*h:.0f} {y(128)}Q{x+s*34:.0f} {y(122)} {x+s*gap/2:.0f} {hand}" stroke="{c}" stroke-width="{15*h:.0f}"/>'
    P+=f'<path d="M{x-9*h:.0f} {y(70)}V{base}M{x+9*h:.0f} {y(70)}V{base}" stroke="{c}" stroke-width="{16*h:.0f}"/>'
    if i%3==1: P+=f'<path d="M{x-14*h:.0f} {y(134)}h{28*h:.0f}L{x+27*h:.0f} {y(42)}h{-54*h:.0f}z" fill="{c}" stroke="{c}" stroke-width="6"/>'
    else: P+=f'<rect x="{x-21*h:.0f}" y="{y(140)}" width="{42*h:.0f}" height="{82*h:.0f}" rx="{17*h:.0f}" fill="{c}" stroke="none"/>'
    P+=f'<circle cx="{x}" cy="{y(165)}" r="{19*h:.0f}" fill="{c}" stroke="none"/>'
people=f'<svg class="people" viewBox="0 0 {gap*len(hs)+14} 214" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A row of people of different heights holding hands"><g fill="none" stroke-linecap="round" stroke-linejoin="round">{P}</g></svg>'
latest=date(max(l['checked'] for l in L))
out=open('template.html').read()
for k,v in dict(NAV=nav,SECS=secs,PEOPLE=people,TOWNS=''.join(f'<option>{t}</option>' for t in T),COUNT=str(len(L)),LATEST=latest).items(): out=out.replace('{{'+k+'}}',v)
open('index.html','w').write(out);print(len(L),'listings',len(out),'bytes')
