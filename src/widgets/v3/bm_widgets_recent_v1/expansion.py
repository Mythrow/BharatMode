"""BM-013 V3: native vector terminal expansion and passenger activity."""
from math import sin, cos, pi
from .airport_base import p, r, l, el, g, mix, terminal
def cl(q):return min(1,max(0,q))
def tween(q):
    q=cl(q)
    return q*q*(3-2*q)
def sl(t,a,b):return tween((t-a)/(b-a))
def plane_points(x,y,w,dx,dy):
    return f'M{x} {y}h{w}l{dx} {dy}h{-w}Z'

def entry(t,b):
    """Same garden terminal with an explicit street-level, lit entrance."""
    navy,white,wood,teal,ice=b['graphite'],b['ivory'],b['saffronOnDark'],b['teal'],b['tealOnDark']
    cx=-22
    a=r(cx-70,-13,140,115,navy,4,ice,3)+r(cx-60,-5,120,103,mix(teal,navy,.35),2)
    a+=p('M-108 -20H49L65 -31H-91Z',wood,white,1.5)+r(-108,-20,157,7,wood,1)
    for y in (19,51):
        a+=l(cx-60,y,cx+60,y,mix(ice,navy,.48),2)
    a+=r(cx-30,16,60,84,mix(navy,white,.14),1,ice,2)
    gap=12+18*(.5+.5*cos(t*2.65))
    a+=r(cx-29,17,29-gap/2,81,mix(ice,navy,.47))+r(cx+gap/2,17,29-gap/2,81,mix(ice,navy,.47))
    a+=l(cx-75,102,cx+73,102,white,3)
    for j in range(3):
        a+=l(cx-48+8*j,-2,cx-22+8*j,12,ice,1.3)
    return a

def terminal_existing(t,b,x,y,z,door=False):
    return terminal(t,b,x,y,z)+ (g(entry(t,b),x,y,z) if door else '')

def extension_assembly(t,d,b):
    """Continuous foundation-to-canopy construction, next to the existing wing."""
    q=cl(t/d)
    dark,ice,white,teal,saffron=b['graphite'],b['tealOnDark'],b['ivory'],b['teal'],b['saffronOnDark']
    out=''
    # Existing terminal is fully established at the cut, before any new element.
    out+=terminal_existing(t,b,331,1000,.55,True)
    x,y=491,1051
    dx,dy=63,-44
    w=354
    out+=p(plane_points(x-12,y+11,w+30,dx+9,dy-4),mix(dark,teal,.20),ice,1.6)
    # Foundation trucks move inside the work zone as the grid and slab fill.
    earth=sl(q,-.07,.22)
    out+=p(plane_points(x,y,w*earth,dx,dy),mix(dark,teal,.45),teal,1.5)
    for j in range(8):
        xx=x+18+j*46
        out+=l(xx,y+3,xx+dx,y+dy-4,mix(dark,ice,.52),1.2)
    slab=sl(q,.15,.39)
    if slab:
        out+=p(plane_points(x,y,w*slab,dx,dy),mix(dark,ice,.27),ice,2)
        out+=r(x,y,w*slab,8,mix(dark,ice,.44),2)
    heights=[]
    for j in range(7):
        h=146*sl(q,-.025+j*.060,.30+j*.049)
        xx=x+7+j*54
        heights.append(h)
        if h:
            out+=l(xx+dx,y+dy,xx+dx,y+dy-h,ice,3)
            out+=l(xx,y,xx,y-h,saffron,5)
            out+=l(xx,y-h,xx+dx,y+dy-h,white,2.7)
    for j in range(6):
        if min(heights[j:j+2])>110:
            xx=x+7+j*54
            out+=l(xx,y-104,xx+54,y-104,saffron,3.8)
            out+=l(xx+dx,y+dy-104,xx+dx+54,y+dy-104,ice,2.7)
    # Glazing fills each completed bay in order, behind amber mullions.
    for j in range(6):
        h=106*sl(q,.46+j*.043,.64+j*.043)
        if h:
            xx=x+13+j*54
            out+=r(xx,y-5-h,43,h,mix(teal,ice,.18+j*.035),1)
            out+=l(xx+20,y-5-h,xx+20,y-5,ice,1.6)
            if h>45:out+=l(xx,y-43,xx+43,y-43,mix(ice,teal,.38),1.5)
    roof=sl(q,.63,.94)
    if roof:
        ry=y-148
        out+=p(plane_points(x-7,ry,(w-12)*roof,dx,dy),saffron,white,2)
        out+=r(x-7,ry,(w-12)*roof,10,mix(saffron,dark,.45),1)
        for j in range(1,14):
            xx=x-7+j*26
            if xx<x-7+(w-12)*roof:out+=l(xx,ry,xx+dx,ry+dy,mix(saffron,dark,.42),1.4)
    # Keep work alive at both ends of the scene, rather than fading in a static render.
    a=8+260*(.5+.5*sin(t*1.16-1.3))
    xx=x+a
    out+=r(xx,y+10,25,9,saffron,2,dark,1)+r(xx+17,y+7,8,8,mix(saffron,white,.70),1)+el(xx+5,y+20,3.5,3.5,dark)+el(xx+20,y+20,3.5,3.5,dark)
    # Amber dashed work-zone edge is schematic, not a map or prediction of actual work.
    for j in range(11):out+=l(x-8+j*34,y+29,x+8+j*34,y+29,mix(saffron,dark,.22),2)
    return out

def passenger(t,b,index):
    phase=(t*.30+index*.255)%1
    # Vanishing perspective along the entry walk, ending inside the doorway.
    x=185+126*phase+12*sin(index*2.1)*(1-phase)
    y=1134-86*phase+5*sin(index*1.6)*(1-phase)
    q=sl(phase,0,.09)*(1-sl(phase,.85,1))
    k=t*8+index*2.7
    ink,teal,amber,pale=b['graphite'],b['teal'],b['saffronText'],b['ivory']
    shirt=[teal,amber,ink,teal][index]
    s=el(0,1,12,3,mix(ink,pale,.66))
    s+=l(-2,-15,-3-4*sin(k),-1,ink,2.6)+l(2,-15,3+4*sin(k),-1,ink,2.6)
    s+=l(4,-25,10,-15+2*sin(k),shirt,2.3)+r(-6,-29,12,16,shirt,3)
    s+=el(0,-35,4.9,5.4,mix(amber,pale,.45))
    s+=l(10,-15,13,-11,ink,1.5)+r(12,-11,7,10,mix(teal,ink,.33),1.8)
    return g(s,x,y,1.17-.30*phase,opacity=q)

def expanded_services(t,d,c,b):
    """Existing entrance stays live while adjacent usable space is revealed."""
    ink,white,ice,tea,amber=b['graphite'],b['ivory'],b['tealOnDark'],b['teal'],b['saffronText']
    scene=''
    # Paving, entry line, and passenger path stay separated from the added wing.
    scene+=p('M155 1089L446 1089L370 1144H142Z',mix(white,tea,.25),mix(white,tea,.58),2)
    for j in range(6):
        scene+=l(151+j*39,1138,211+j*38,1093,mix(white,tea,.62),1.2)
    scene+=terminal_existing(t,b,320,985,.55,True)
    opening=scene+''.join(passenger(t,b,index) for index in range(4))
    scene=g(opening,x=175*(1-sl(t,3.52,4.66)))
    reveal=sl(t,4.42,5.93)
    x,y,w,dx,dy=472,1043,363,63,-43
    if reveal:
        # Linkway and the new concourse grow in the same screen direction.
        scene+=p('M437 1006L489 979V1027L437 1052Z',mix(tea,white,.47),tea,2)
        X=x+w*reveal
        scene+=p(plane_points(x,y,w*reveal,dx,dy),mix(tea,white,.53),ink,2.3)
        scene+=p(f'M{x} {y-120}H{X}L{X+dx} {y-120+dy}H{x+dx}Z',mix(tea,white,.86),tea,2)
        scene+=p(f'M{X} {y-120}L{X+dx} {y-120+dy}V{y+dy}L{X} {y}Z',mix(tea,white,.59),tea,2)
        scene+=p(f'M{x} {y-120}H{X}V{y}H{x}Z',mix(tea,white,.92),ink,2)
        # Cutaway shell: slab edge, overhead plenum, support grid, windows and seats.
        for off in (0,31,105,120):
            scene+=l(x,y-off,X,y-off,mix(tea,ink,.34),2.5 if off in (0,120) else 1.4)
        for j in range(1,7):
            xx=x+j*49
            if xx>=X:break
            scene+=l(xx,y,xx,y-120,mix(tea,ink,.24),2)
            win=min(34,max(0,X-xx-5))
            scene+=r(xx+5,y-96,win,41,mix(tea,white,.61),1)+l(xx+5,y-68,xx+5+win,y-68,tea,1.1)
            if win>12:
                scene+=r(xx+8,y-47,win-5,6,mix(tea,ink,.32),2)+l(xx+12,y-40,xx+12,y-35,ink,1.4)
        duct=sl(t,c['duct'],c['duct']+1.10)
        if duct and X>x+31:
            xx=x+(X-x-22)*duct
            scene+=p(f'M{x+8} {y-109}H{xx+5}',stroke=tea,w=8)+p(f'M{x+8} {y-109}H{xx+5}',stroke=ice,w=3)
            for off in (60,159,259):
                if x+off<xx:
                    scene+=p(f'M{x+off} {y-109}v8h17',stroke=tea,w=4)
        data=sl(t,c['data'],c['data']+.85)
        if data and X>x+35:
            xx=x+(X-x-15)*data
            scene+=p(f'M{x+9} {y-15}H{xx}',stroke=amber,w=3)
            for off in (48,142,235,311):
                if x+off<xx:scene+=el(x+off,y-15,4,4,amber)
            pulse=x+9+(xx-x-9)*((t*1.65)%1)
            scene+=el(pulse,y-15,3,3,white)
    return scene

