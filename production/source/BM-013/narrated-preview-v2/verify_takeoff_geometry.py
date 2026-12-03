"""Validate projected motion, occlusion, and untouched V1 opening chrome."""
import json, math
from pathlib import Path
from PIL import ImageChops
from render_preview import Frame, R, B, cropped_art
from takeoff import pose, opening_jet

D=R.D[0]
rows=[]
for k in [0,29,48,72,95,120,144,168,192,216,240,264,288,312,336,364]:
    t=k/60
    x,y,pitch,scale=pose(t,D)
    dx,dy,_,_=pose(t+.0001,D)
    if t>=.48:assert abs(math.degrees(math.atan2(dy-y,dx-x))-pitch)<.001
    revised=Frame(0,t)
    original=Frame(0,t)
    original.hero=lambda: R.Frame.hero(original)
    clean=Frame(0,t)
    clean.hero=lambda: clean.subject(R.terminal(t,B,540,950,1.03),(142,733,945,1102),slide=23)
    new,old,nojet=revised.run(),original.run(),clean.run()
    assert revised.bounds==original.bounds==clean.bounds
    for box in [(0,0,1080,610),(0,1530,1080,1920)]:
        assert ImageChops.difference(new.crop(box),old.crop(box)).getbbox() is None
    tile=cropped_art(opening_jet(t,D,B)[0]).getchannel('A')
    total=tile.histogram()[0]
    total=tile.width*tile.height-total
    change=ImageChops.difference(new,nojet)
    mask=ImageChops.lighter(ImageChops.lighter(change.getchannel('R'),change.getchannel('G')),change.getchannel('B'))
    seen=mask.width*mask.height-mask.histogram()[0]
    assert seen<=total
    terminal_mask=cropped_art(clean.hero()).getchannel('A')
    overlap=ImageChops.multiply(tile,terminal_mask)
    rows.append(dict(frame=k,x=x,y=y,pitchDeg=pitch,jetPixels=total,visibleJetPixels=seen,
                     terminalOverlapPixels=overlap.width*overlap.height-overlap.histogram()[0]))
assert rows[1]['jetPixels']>0 and rows[1]['visibleJetPixels']==0
assert any(.05<r['visibleJetPixels']/r['jetPixels']<.9 for r in rows if r['jetPixels'])
assert rows[-1]['terminalOverlapPixels']==0 and rows[-1]['visibleJetPixels']/rows[-1]['jetPixels']>.90
assert all(a['x']<b['x'] and a['y']>b['y'] for a,b in zip(rows[1:],rows[2:]))
(Path(__file__).resolve().parents[1]/'out/opening-motion-qa.json').write_text(json.dumps(rows,indent=2)+'\n')
print([(r['frame'],r['visibleJetPixels'],r['jetPixels']) for r in rows])
