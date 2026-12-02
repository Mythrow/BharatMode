import math
from .art import mix,R,L,C,P,G
class UtilityArt:
 def __init__(self,B,th,t):
  self.B=B;self.bg=th['bg'];self.ink=th['text'];self.t=t;self.ac=B['primary'];self.aux=th['teal'];self.steel=mix(B['graphite'],B['tealOnDark'],.38);self.edge=mix(B['ivory'],self.steel,.43);self.shade=mix(B['charcoal'],B['teal'],.24);self.light=mix(self.steel,B['ivory'],.32);self.glass=mix(B['teal'],B['charcoal'],.25)
 def pylon(self):
  b=L([(0,175),(43,0),(86,175)],self.steel,5)+L([(11,132),(74,132),(23,88),(64,88),(34,44),(53,44)],self.light,3)+L([(9,53),(77,53)],self.edge,4)+L([(-9,96),(95,96)],self.edge,4)
  for x,y in [(9,53),(77,53),(-9,96),(95,96)]:b+=L([(x,y),(x,y+12)],self.light,2)+C(x,y+13,3,self.ac)
  return b
 def pending_pylon(self):
  # Neutral signal movement: pending connection, not an energized grid.
  b=self.pylon();q=(self.t*.62)%1;y=22+127*q;x=43
  b+=G(L([(x-15,y),(x+15,y)],self.aux,2.4)+C(x,y,4,self.aux),alpha=.35+.55*math.sin(math.pi*q))
  return b
 def building(self,w,h,lit=1):
  b=R(0,-h,w,h,self.steel,self.edge,1.4)+P([(w,-h),(w+19,-h+12),(w+19,0),(w,0)],self.shade,self.edge,1)+P([(0,-h),(19,-h-11),(w+19,-h-11),(w,-h)],self.light)
  for y in range(int(-h)+22,-15,28):
   for x in range(11,int(w)-10,24):b+=R(x,y,12,13,self.ac if lit and (int(self.t*2)+x+y)%5<2 else self.glass,rx=1)
  return b
