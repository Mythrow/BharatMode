TEAL='#117A7A'; PEACH='#FFBE91'
def rect(x,y,w,h,fill,rx=0,stroke='none',sw=1,op=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def path(d,c,w=3,fill='none',op=1):return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def line(x,y,X,Y,c,w=3,op=1):return path(f'M{x} {y} L{X} {Y}',c,w,op=op)

def chip(x,y,w,h,t,dark=True):
 # Layered substrate, etched traces, pins and fine die cells.
 c='#71D3CC' if dark else TEAL; a=rect(x-w/2+12,y-h/2+18,w,h,'#111F2A',20,op=.4)
 a+=rect(x-w/2,y-h/2,w,h,'#163A44' if dark else '#C9DCD3',20,c,3)
 for j in range(15):
  xx=x-w/2+22+j*(w-44)/14
  for sg in [-1,1]:a+=line(xx,y+sg*h/2,xx,y+sg*(h/2+24),c,3,.8)
 for j in range(10):
  yy=y-h/2+20+j*(h-40)/9
  for sg in [-1,1]:a+=line(x+sg*w/2,yy,x+sg*(w/2+24),yy,c,3,.8)
 a+=rect(x-w*.34,y-h*.34,w*.68,h*.68,'#0D202A' if dark else '#E8F0E7',8,c,2)
 for j in range(8):
  for k in range(5):
   xx=x-w*.30+j*w*.076;yy=y-h*.28+k*h*.112;active=(j+2*k+int(t*3))%7==0
   a+=rect(xx,yy,w*.062,h*.089,PEACH if active else c,2,op=.85 if active else .24)
 return a

