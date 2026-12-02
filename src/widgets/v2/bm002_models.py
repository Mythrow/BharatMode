"""Exact extracted editorial model source; no episode chrome, text, music or private media."""
import math, html
IV='#FFF7EB'
TEAL='#117A7A'
OR='#E8752E'
MINT='#70D3CC'

def rect(x,y,w,h,fill,rx=0,stroke='none',sw=1,op=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def circ(x,y,r,fill,stroke='none',sw=1,op=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def path(d,c,w=3,fill='none',op=1):return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def line(x,y,X,Y,c,w=3,op=1):return path(f'M{x} {y} L{X} {Y}',c,w,op=op)

def group(s,id,op=1,transform=''):return f'<g id="{id}" opacity="{op}" transform="{transform}">{s}</g>'

def pulse(x,y,t,c,r=7):return circ(x,y,r*2.7,c,op=.09+.08*math.sin(t*4))+circ(x,y,r,c,op=.7+.3*math.sin(t*4))

def vial(x,y,s=1,c=MINT):
 return group(rect(-34,-75,68,35,'#A7BBC0',9)+rect(-42,-48,84,138,'#C8E2DB',20,'#6EA6A3',3)+rect(-35,16,70,66,'#117A7A',15,op=.75)+rect(-35,-10,70,35,IV,3)+line(-12,7,12,7,c,5)+line(-29,-31,-29,50,'#FFFFFF',4,.7),'vial',1,f'translate({x} {y}) scale({s})')

def kit(x,y,s=1):
 return group(rect(-105,-48,210,96,'#D6E4DF',18,'#79A6A3',3)+rect(-78,-24,98,48,'#F8F8EF',7)+line(-52,-14,-52,14,TEAL,5)+line(-20,-14,-20,14,OR,5)+circ(66,0,17,'#839F9B','#B1C4BE',3),'diagnostic',1,f'translate({x} {y}) scale({s})')

def cell(x,y,r,c=MINT,t=0):
 return circ(x,y,r,c,op=.17)+circ(x,y,r,'none',c,3,.7)+circ(x+5,y-8,r*.36,c,op=.58)+circ(x-12,y+12,r*.12,IV,op=.6)+pulse(x+r*.72,y-r*.52,t,c,3)

def microscope(x,y,s=1):
 # Open-canvas vector instrument; no enclosing graphic panel.
 d=path('M-40 -116 C110 -109 150 -26 131 92 C118 170 54 198 -22 194', '#2D555A',40)+path('M-40 -116 C110 -109 150 -26 131 92 C118 170 54 198 -22 194','#6D9793',18)+rect(-158,177,280,39,'#283F48',15)+rect(-100,146,174,26,'#507977',10)
 d+=group(rect(-40,-105,80,165,'#38585C',18)+rect(-48,-135,96,48,'#1A3137',12)+rect(-26,56,52,47,'#607D7E',7)+rect(-22,95,44,31,'#263B42',6),'optical-head',1,'rotate(31 -25 -55) translate(-30 -45)')
 d+=rect(-157,60,186,23,'#283F48',8)+rect(-99,51,92,9,'#A9D6CB',3)+circ(95,45,23,'#263F46','#86AAA4',4)+circ(95,45,9,'#567B78')
 return group(d,'microscope',1,f'translate({x} {y}) scale({s})')
