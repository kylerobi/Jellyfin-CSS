# Loads the demo library's metadata and artwork into a Jellyfin 12 test server.
import json, sys, os, re, base64, urllib.request, urllib.parse, random, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import *
B = os.environ.get('JF', 'http://localhost:8096'); TOK = os.environ['JF_TOKEN']
ART = os.environ.get('ART', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art'))
H = {'Authorization': f'MediaBrowser Client="demo", Device="demo", DeviceId="demo-loader", Version="1", Token="{TOK}"'}
def req(m, p, body=None, ctype='application/json', raw=False):
    data = body if raw else (json.dumps(body).encode() if body is not None else None)
    r = urllib.request.Request(B + p, data=data, method=m, headers={**H, 'Content-Type': ctype})
    with urllib.request.urlopen(r) as res:
        t = res.read(); return json.loads(t) if t and res.headers.get_content_type() == 'application/json' else None
def img(iid, kind, path, idx=None):
    if not os.path.exists(path): return
    try:
        for _ in range(6): req('DELETE', f'/Items/{iid}/Images/{kind}/0')
    except Exception: pass
    ct = 'image/png' if path.endswith('.png') else 'image/jpeg'
    req('POST', f'/Items/{iid}/Images/{kind}' + (f'/{idx}' if idx is not None else ''), base64.b64encode(open(path, 'rb').read()), ct, raw=True)
uid = req('GET', '/Users/Me')['Id']
def items(t, extra=''): return req('GET', f'/Items?Recursive=true&IncludeItemTypes={t}&userId={uid}&Fields=People,Overview,Genres,ProviderIds{extra}')['Items']
def update(iid, **kw):
    dto = req('GET', f'/Items/{iid}?userId={uid}'); dto.update(kw); dto['LockData'] = True
    req('POST', f'/Items/{iid}', dto)
OLD = {"Echoes in Blue":(2017,"A sound engineer chases a song she heard once on a night ferry.",["Drama","Music"],6.9,"PG-13"),
 "Iron Valley":(2018,"Miners in a dying town stage one last strike.",["Drama","History"],7.3,"R"),
 "Midnight Express Line":(2022,"A night train, a missing passenger and nine suspects.",["Mystery","Thriller"],7.7,"PG-13"),
 "Northern Lights":(2019,"A research team in the far north races a storm to record the brightest aurora in a century.",["Adventure"],6.5,"PG"),
 "Paper Kingdoms":(2023,"A young illustrator's drawings start changing the town around her.",["Fantasy","Family"],7.9,"PG"),
 "Summer of Stars":(2020,"Teenagers at a mountain observatory camp spend one summer under the sky.",["Drama","Romance"],7.0,"PG-13"),
 "The Quiet Harbor":(2021,"A retired captain returns to the harbor town she left thirty years ago.",["Drama"],7.4,"PG")}
movies = {re.sub(r' \(\d{4}\)$', '', m['Name']): m for m in items('Movie')}
allm = {**{t: v for t, v in OLD.items()}, **{t: (y, o, g, r, oc) for t, y, o, g, r, oc, s in NEW_MOVIES}}
for i, (t, (y, o, g, r, oc)) in enumerate(allm.items()):
    m = movies.get(t)
    if not m: print('missing', t); continue
    rnd = random.Random(i); cast = rnd.sample(PEOPLE, 4)
    update(m['Id'], Name=t, ProductionYear=y, PremiereDate=f'{y}-0{rnd.randint(1,9)}-1{rnd.randint(0,9)}T00:00:00Z', Overview=o, Genres=g, CommunityRating=r,
           OfficialRating=oc, RunTimeTicks=rnd.randint(88, 138) * 600000000, Studios=[{'Name': rnd.choice(['Northlight Pictures', 'Harbor Films', 'Paper Moon Studio'])}],
           People=[{'Name': n, 'Role': f'Character {j+1}', 'Type': 'Actor'} for j, (n, _) in enumerate(cast)] + [{'Name': rnd.choice(DIRECTORS), 'Type': 'Director'}],
           Taglines=[])
    for kind, suf in (('Primary', '-poster.jpg'), ('Backdrop', '-backdrop.jpg'), ('Thumb', '-thumb.jpg'), ('Logo', '-logo.png')):
        p = os.path.join(ART, t + suf)
        if kind == 'Primary' and not os.path.exists(p): p = os.path.join(ART, t + '-poster.png')
        img(m['Id'], kind, p)
series = {re.sub(r' \(\d{4}\)$', '', s['Name']): s for s in items('Series')}
for t, y, o, g, r, oc, sty, seasons, eps in SHOWS:
    s = series[t]; rnd = random.Random(t)
    update(s['Id'], Name=t, ProductionYear=y, PremiereDate=f'{y}-03-01T00:00:00Z', Overview=o, Genres=g, CommunityRating=r, OfficialRating=oc, Status='Continuing',
           People=[{'Name': n, 'Role': f'Character {j+1}', 'Type': 'Actor'} for j, (n, _) in enumerate(rnd.sample(PEOPLE, 4))])
    for kind, suf in (('Primary', '-poster.jpg'), ('Backdrop', '-backdrop.jpg'), ('Thumb', '-thumb.jpg'), ('Logo', '-logo.png')): img(s['Id'], kind, os.path.join(ART, t + suf))
    for se in req('GET', f'/Shows/{s["Id"]}/Seasons?userId={uid}')['Items']:
        img(se['Id'], 'Primary', os.path.join(ART, f'{t}-S{se["IndexNumber"]}-poster.jpg'))
    ep = req('GET', f'/Shows/{s["Id"]}/Episodes?userId={uid}')['Items']
    ep.sort(key=lambda e: (e.get('ParentIndexNumber', 0), e.get('IndexNumber', 0)))
    for k, e in enumerate(ep):
        update(e['Id'], Name=eps[k], Overview=f'{eps[k]}: a new chapter for the crew of {t}.', RunTimeTicks=rnd.randint(38, 58) * 600000000,
               PremiereDate=f'{y + e.get("ParentIndexNumber", 1) - 1}-04-{k % 28 + 1:02d}T00:00:00Z', CommunityRating=round(rnd.uniform(7, 9), 1))
        img(e['Id'], 'Primary', os.path.join(ART, f'{t}-E{k}.jpg'))
for i, n in enumerate([p[0] for p in PEOPLE] + DIRECTORS):
    p = req('GET', f'/Persons?searchTerm={urllib.parse.quote(n)}&userId={uid}')['Items']
    if p: img(p[0]['Id'], 'Primary', os.path.join(ART, f'person-{i}.jpg'))
# library covers
for lib in req('GET', '/Library/VirtualFolders'):
    path = os.path.join(ART, f'library-{lib["Name"].lower()}.jpg'); img(lib['ItemId'], 'Primary', path)
try: req('POST', f'/UserImage?userId={uid}', base64.b64encode(open(os.path.join(ART, 'avatar.png'), 'rb').read()), 'image/png', raw=True)
except Exception as e: print('avatar', e)
# watch history: Continue Watching and Next Up
now = datetime.datetime.now(datetime.UTC).replace(tzinfo=None)
def ud(iid, **kw): req('POST', f'/UserItems/{iid}/UserData?userId={uid}', kw)
movies = {re.sub(r' \(\d{4}\)$', '', m['Name']): m for m in items('Movie', ',RunTimeTicks')}
for j, (t, frac) in enumerate((('Velvet Static', .42), ('Deep Field', .67), ('Glass Horizon', .18))):
    rt = req('GET', f'/Items/{movies[t]["Id"]}?userId={uid}')['RunTimeTicks']
    ud(movies[t]['Id'], PlaybackPositionTicks=int(rt * frac), LastPlayedDate=(now - datetime.timedelta(hours=j + 1)).isoformat() + 'Z')
for t in ('Northern Lights', 'The Quiet Harbor', 'Iron Valley'): ud(movies[t]['Id'], Played=True, LastPlayedDate=(now - datetime.timedelta(days=3)).isoformat() + 'Z')
for t, n, part in (('The Cartographers', 7, .55), ('Neon District', 2, 0), ('Slow Tides', 3, .3)):
    ep = sorted(req('GET', f'/Shows/{series[t]["Id"]}/Episodes?userId={uid}')['Items'], key=lambda e: (e.get('ParentIndexNumber', 0), e.get('IndexNumber', 0)))
    for k in range(n): ud(ep[k]['Id'], Played=True, LastPlayedDate=(now - datetime.timedelta(days=2, minutes=60 - k)).isoformat() + 'Z')
    if part:
        rt = req('GET', f'/Items/{ep[n]["Id"]}?userId={uid}')['RunTimeTicks']
        ud(ep[n]['Id'], PlaybackPositionTicks=int(rt * part), LastPlayedDate=(now - datetime.timedelta(minutes=30 * n)).isoformat() + 'Z')
for t in ('Paper Kingdoms', 'Deep Field', 'The Cartographers'):
    iid = (movies.get(t) or series.get(t))['Id']; req('POST', f'/UserFavoriteItems/{iid}?userId={uid}')
print('loaded')
