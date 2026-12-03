"""Validate the authored count-up frames and track widths, not just endpoints."""
from xml.etree import ElementTree as ET
from render_preview import Frame, S, T, R

for i, top, bottom, second_start in [(4,25,45,25),(5,45,44.5,0)]:
    delay=R.CUE[i]['target' if i==4 else 'actual']
    exact_bottom=45 if i==4 else 44.47
    rows=[]
    for k in range(S[i]['speechFrames']):
        f=Frame(i,k/60,False)
        svg=ET.fromstring('<svg>'+f.capacity()+'</svg>')
        nums=[float(s.split()[0]) for lane,s,_ in f.bounds if s.endswith(' million')]
        if k==0:assert nums==[0]
        early=k/60<delay
        assert len(nums)==(1 if early else 2)
        tracks=[r for r in svg if float(r.attrib['width'])==740 and r.attrib['fill']==R.mix(f.bg,f.ink,.17)]
        assert len(tracks)==len(nums)
        fills=tuple(sum(float(r.attrib['width']) for r in svg if int(r.attrib['y'])==y and r.attrib['fill']!=tracks[0].attrib['fill']) for y in (884,1288))
        for x,w in zip(nums,fills):assert abs(x-45*w/740)<=.52
        rows.append((nums[0],nums[-1] if not early else None,*fills))
    assert rows[-1][0]==top and rows[-1][1]==bottom
    assert abs(rows[-1][3]-740*exact_bottom/45)<.001
    assert len(set(r[0] for r in rows))>=16
    lower=[r for r in rows if r[1] is not None]
    assert abs(lower[0][1]-second_start)<=.1 and len(set(r[1] for r in lower))>=12
    assert all(a[0]<=b[0] and a[2]<=b[2] for a,b in zip(rows,rows[1:]))
    assert all(a[1]<=b[1] and a[3]<=b[3] for a,b in zip(lower,lower[1:]))
print('Both capacity scenes: animated opening counters and fills, correct endpoints, no regressions.')
