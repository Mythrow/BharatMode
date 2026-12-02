"""Shared vertical-composition QA for source-rendered videos and thumbnails.
Input: measured visible bounds in authored order, safe editorial lane, semantic
bands. A band can contain intentionally related elements (e.g. headline lines).
No fixed universal pixel gap. Relative imbalance is a blocking diagnostic until
corrected or explicitly justified for that exact state/flag by a reviewer.
Fixed chrome and reserved UI areas do not belong in the editorial lane.
"""
import argparse
import json
import math
from statistics import median
from pathlib import Path


def inspect_layout(elements, lane, *, context, exceptions=None):
    if not isinstance(context, str) or not context.strip():
        raise ValueError('Identify scene/cover and animation state')
    if len(lane) != 2 or not all(math.isfinite(x) for x in lane) or lane[1] <= lane[0]:
        raise ValueError('Invalid editorial lane')
    if not elements:
        raise ValueError('Measured visible element bounds required')
    names = set(); bands = []; gaps = []; previous = None
    errors = []
    for item in elements:
        name, group, b = item['id'], item['band'], item['bounds']
        if not name or name in names or not group or len(b) != 4 or not all(math.isfinite(v) for v in b) or b[2] <= b[0] or b[3] <= b[1]:
            raise ValueError('Invalid/duplicate measured bounds: '+str(name))
        names.add(name)
        if b[1] < lane[0] or b[3] > lane[1]:
            errors.append('outside-lane:'+name)
        if previous:
            gap = b[1] - previous['bounds'][3]
            gaps.append({'from':previous['id'],'to':name,'px':gap,'withinBand':previous['band']==group})
            if gap < 0: errors.append('vertical-overlap:'+previous['id']+':'+name)
        if bands and bands[-1]['id']==group:
            bands[-1]['bottom']=max(bands[-1]['bottom'],b[3])
        else:
            if any(g['id']==group for g in bands): raise ValueError('Noncontiguous semantic band: '+group)
            bands.append({'id':group,'top':b[1],'bottom':b[3]})
        previous=item
    top=bands[0]['top']-lane[0]; bottom=lane[1]-bands[-1]['bottom']
    between=[{'from':a['id'],'to':b['id'],'px':b['top']-a['bottom']} for a,b in zip(bands,bands[1:])]
    pos=[g['px'] for g in between if g['px']>=0]
    typical=median(pos) if pos else None
    flags=[]
    if typical is not None:
        # Relative diagnostic thresholds, not universal design spacing. Large
        # neighboring spaces or movable outer slack indicate redistribution is possible.
        for k,g in enumerate(between):
            v=g['px']; adjacent=[x['px'] for x in between[max(0,k-1):k+2] if x is not g]
            available=max([top,bottom,*adjacent,0])
            if v>=0 and ((typical>0 and v < .65*typical and available>1.5*v) or (available>0 and v < .40*available)):
                flags.append('compressed-band:'+g['from']+':'+g['to'])
        if len(between)>=2 and typical>0:
            # Inner grouping is preserved; only flag unusually concentrated stacks.
            if max(top,bottom)>2.5*typical and abs(top-bottom)>1.5*typical:
                flags.append('unbalanced-outer-slack')
    exceptions=exceptions or {}
    if set(exceptions)-set(flags): raise ValueError('Exception must identify an actual current flag')
    for flag, reason in exceptions.items():
        if not isinstance(reason,str) or len(reason.strip())<35:
            raise ValueError('Specific visual justification required: '+flag)
    unresolved=[f for f in flags if f not in exceptions]
    return {'context':context,'lane':list(lane),'elementGapsPx':gaps,'bands':bands,'bandGapsPx':between,'outerSlackPx':{'top':top,'bottom':bottom},'reservedOutsideLaneExcluded':True,'medianBandGapPx':typical,'hardErrors':errors,'flags':flags,'exceptions':exceptions,'unresolved':unresolved,'passed':not(errors or unresolved)}


def require_layout(elements,lane,*,context,exceptions=None):
    report=inspect_layout(elements,lane,context=context,exceptions=exceptions)
    if not report['passed']: raise ValueError('Spatial composition blocked: '+json.dumps(report))
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest',type=Path,help='JSON with states [{elements,lane,context,exceptions?}]')
    parser.add_argument('--report',type=Path,required=True)
    args=parser.parse_args(); states=json.loads(args.manifest.read_text())['states']
    if not states: raise SystemExit('No measured layout states')
    reports=[inspect_layout(**state) for state in states]
    args.report.write_text(json.dumps({'states':reports,'passed':all(r['passed'] for r in reports)},indent=2)+'\n')
    raise SystemExit(0 if all(r['passed'] for r in reports) else 1)
