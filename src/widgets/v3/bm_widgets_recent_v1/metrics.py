"""Isolated numeric mechanisms from BM-013 and BM-014.
Original formulas and geometry preserved; labels stay in a separate layer.
Caller must supply verified factual values and validate any new use.
"""
import math
from .airport_base import r, mix
from .expansion import sl

def number_fill(t, start, duration, initial, end, maximum, *, ease_kind='smoothstep'):
    if not all(math.isfinite(x) for x in (t,start,duration,initial,end,maximum)) or duration<=0 or maximum<=0 or min(initial,end)<0 or max(initial,end)>maximum:
        raise ValueError('invalid numeric fill range')
    if ease_kind=='smoothstep':
        q=sl(t,start,start+duration)
    elif ease_kind=='cubic-out':
        q=1-(1-max(0,min(1,(t-start)/duration)))**3
    else:
        raise ValueError('unsupported ease')
    n=initial+(end-initial)*q
    return n,n/maximum

def capacity(t,b,th):
    rows=[]
    for start,duration,initial,end,color,y in ((0,1.35,0,25,th['teal'],884),(3.312,1.15,25,45,b['primary'],1288)):
        if t>=start:
            n,q=number_fill(t,start,duration,initial,end,45)
            w=q*740
            rows.append((r(170,y,740,22,mix(th['bg'],th['text'],.17),11)+(r(170,y,w,22,color,min(11,w/2)) if w>0 else ''),round(n)))
    return ''.join(a for a,_ in rows),[y for _,y in rows]

def baseline(t,b,th):
    if t<.64:return ''
    _,q=number_fill(t,.64,1.25,0,1,1)
    return r(164,815,752,23,mix(th['bg'],th['text'],.17),11.5)+r(164,815,752*q,23,th['teal'],11.5)

def columns(t,b,th):
    # Isolated chart: authored widths, scale and easing. Local sample cues, not audio.
    out=''; numbers=[]
    for j,(x,y,start) in enumerate(((284,26.7,.38),(796,63.9,3.15))):
        out+=r(x-112,794,224,370,mix(th['bg'],th['text'],.17),15)
        if t>=start:
            n,q=number_fill(t,start,1.2,0,y,70,ease_kind='cubic-out')
            h=370*q
            out+=r(x-112,1164-h,224,h,(th['teal'],b['primary'])[j],13)
            numbers.append(round(n,1))
    return out,numbers

def target_rows(t,b,th):
    out=''; numbers=[]
    for j,v in enumerate((94.3,91.5,96.4)):
        row=.14+j*.23
        if t<row:continue
        y=847+j*239
        n,q=number_fill(t,.9+j*1.22,.7,0,v,100,ease_kind='cubic-out')
        out+=r(167,y,746,23,mix(th['bg'],th['text'],.17),11.5)+r(167,y,746*q,23,th['teal'] if v>=95 else b['primary'],11.5)
        x=167+746*.95
        out+=f'<path d="M{x} {y-13}v49" stroke="{th["text"]}" stroke-width="3"/>'
        numbers.append(round(n,1))
    return out,numbers
