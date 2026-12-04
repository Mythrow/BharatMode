"""Original editable SVG artwork for the fictional civilian marine-navigation example."""
import math

MARINE_DEFS='''
<linearGradient id="sea-depth" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#D9EAE1" stop-opacity="0"/>
 <stop offset=".14" stop-color="#B9D9CE" stop-opacity=".74"/>
 <stop offset=".44" stop-color="#78AFA7" stop-opacity=".8"/>
 <stop offset=".77" stop-color="#5B9895" stop-opacity=".55"/>
 <stop offset="1" stop-color="#C5E1D6" stop-opacity="0"/>
</linearGradient>
<linearGradient id="sea-foam" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#F8FFF5" stop-opacity="0"/>
 <stop offset=".4" stop-color="#F5FBF1" stop-opacity=".72"/>
 <stop offset="1" stop-color="#FFF7EB"/>
</linearGradient>
<linearGradient id="boat-side" x1="0" y1="0" x2=".31" y2="1">
 <stop offset="0" stop-color="#38676F"/>
 <stop offset=".49" stop-color="#204957"/>
 <stop offset=".95" stop-color="#0F2535"/>
</linearGradient>
<linearGradient id="boat-deck" x1="0" y1="0" x2=".5" y2="1">
 <stop offset="0" stop-color="#C5D9D2"/><stop offset="1" stop-color="#72928F"/>
</linearGradient>
<linearGradient id="boat-bridge" x1="0" y1="0" x2="1" y2=".7">
 <stop offset="0" stop-color="#FFF7EB"/><stop offset=".7" stop-color="#CFDFD8"/><stop offset="1" stop-color="#7A999A"/>
</linearGradient>
<linearGradient id="boat-glass" x1="0" y1="0" x2=".2" y2="1">
 <stop offset="0" stop-color="#527C85"/><stop offset=".45" stop-color="#254550"/><stop offset="1" stop-color="#123039"/>
</linearGradient>
<linearGradient id="boat-haze" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#A7BEB6" stop-opacity=".34"/><stop offset="1" stop-color="#B2CBC0" stop-opacity="0"/>
</linearGradient>
'''

def vessel():
    """Schematic offshore workboat. A high bridge, railings and deck fittings are visible at phone scale."""
    parts=['''
     <path d="M-239-7L-187-44 122-67 245-34 203 19-197 47Z" fill="url(#boat-deck)" stroke="#506B6E" stroke-width="2.6" stroke-linejoin="round"/>
     <path d="M-240-3L-197 47 203 19 245-34 231 13Q214 55 139 75L-193 93Q-220 79-229 50Z" fill="url(#boat-side)" stroke="#183844" stroke-width="4" stroke-linejoin="round"/>
     <path d="M203 19L245-34 231 13Q214 55 145 73L164 58Z" fill="#416D73" opacity=".72"/>
     <path d="M-215 67L163 41 219 19 229 3" fill="none" stroke="#D6E3D8" stroke-width="3" opacity=".58"/>
     <path d="M-207 78L159 53Q194 47 217 28" fill="none" stroke="#E8752E" stroke-width="6" stroke-linecap="round"/>
     <path d="M-237-6L-197 47 203 18 243-32" fill="none" stroke="#D2E3D6" stroke-width="4" stroke-linejoin="round"/>
     <path d="M-216-9L-186-32 119-55 219-35 192 7-193 35Z" fill="none" stroke="#486D71" stroke-width="2"/>
     <path d="M-204 4L-174-18-120-23-135 17-182 24Z" fill="#698782" stroke="#BDCAC1" stroke-width="2"/>
     <path d="M-197 5L-153-1M-190 12L-156 7M-186 18L-158 15" stroke="#D3E1D7" stroke-width="1.5"/>
     <path d="M-129 17L-117-97-75-131 51-144 105-120 114-24 73-3Z" fill="url(#boat-bridge)" stroke="#4B6F74" stroke-width="2.6" stroke-linejoin="round"/>
     <path d="M73-94L105-120 114-24 73-3Z" fill="#769293" stroke="#507174" stroke-width="2.2"/>
     <path d="M-117-97L-75-131 51-144 105-120 73-94Z" fill="#FFF7EB" stroke="#658586" stroke-width="2.4"/>
     <path d="M-109-88L68-85 70-48-112-39Z" fill="url(#boat-glass)" stroke="#527479" stroke-width="2.6"/>
     <path d="M76-86L101-107 104-66 77-48Z" fill="url(#boat-glass)" stroke="#527479" stroke-width="2"/>
     <path d="M-109-81L68-79M82-83L100-96" stroke="#A0C4C5" stroke-width="2.4" opacity=".7"/>
     <path d="M-116-34L74-42 106-61" stroke="#E8752E" stroke-width="4" fill="none"/>
     <path d="M-105-32L-105-2-82-5-82-33ZM-74-28L-74-13-48-16-48-30Z" fill="#648787" stroke="#DEE8D9" stroke-width="1.8"/>
     <path d="M-85-118L-61-127 45-137 82-122" fill="none" stroke="#9DB8AF" stroke-width="1.9"/>
     <path d="M-38-126L-25-147 13-149 31-135" fill="#648488" stroke="#48696B" stroke-width="2.3"/>
     <path d="M-14-144L-7-188M-22-174L22-178M-9-182L11-190" fill="none" stroke="#355A64" stroke-width="4" stroke-linecap="round"/>
     <path d="M-25-177L18-182" stroke="#F4EEE2" stroke-width="5" stroke-linecap="round"/>
     <circle cx="12" cy="-190" r="4.5" fill="#E8752E"/>
     <path d="M39-133Q50-153 63-141L65-133Z" fill="#F1F5E9" stroke="#5F8085" stroke-width="2"/>
     <path d="M129-23L173-30 195-20 183-6 134 0Z" fill="#557675" stroke="#A9C3B7" stroke-width="2"/>
     <path d="M137-17L177-23M140-10L181-16" stroke="#D9E8DB" stroke-width="1.25"/>
     <path d="M-225-31L-201-57-131-62M-224-30L-219-12M-203-55L-196-37M-176-57L-170-39M-152-59L-146-41M-213-39L-197-49-132-54" fill="none" stroke="#D4E7DC" stroke-width="2.15" stroke-linecap="round"/>
     <path d="M118-78L171-82 219-62 238-46M118-78L123-67M146-80L150-63M171-82L178-65M201-70L207-54M221-59L226-43M122-71L171-76 220-54 235-41" fill="none" stroke="#D4E7DC" stroke-width="2.15" stroke-linejoin="round"/>
     <path d="M-175 30L-149 27-146 38-172 42Z M108 13L131 10 132 20 108 22Z" fill="#456B70" stroke="#DAE7DB" stroke-width="1.5"/>
     <circle cx="118" cy="21" r="4" fill="#E8752E"/><circle cx="-184" cy="39" r="3.2" fill="#70D3CC"/>
     ''']
    for x in (-86,-59,-32,-5,22,49):
        parts.append(f'<path d="M{x}-86L{x-2}-43" stroke="#C5D9D1" stroke-width="2"/>')
    for x,y in ((-147,58),(-119,56),(-90,54),(116,38),(142,35),(-160,29),(154,-14)):
        parts.append(f'<circle cx="{x}" cy="{y}" r="2.8" fill="#B4CAC3" opacity=".85"/>')
    for x,y in ((-142,36),(-178,23),(181,-2)):
        parts.append(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="4.7" fill="#213E44" stroke="#6B9696" stroke-width="1.7"/>')
    return ''.join(parts)

BOAT=vessel()

def environment(t):
    a=['''
     <path d="M0 758Q138 770 246 752T466 775Q583 797 699 774T1080 753V1460H0Z" fill="url(#sea-depth)"/>
     <path d="M0 857L77 833 112 837 156 816 199 826 235 818 289 832 319 845 378 861 425 862 459 872H0Z" fill="#78978F" opacity=".24"/>
     <path d="M0 852L50 849 78 858 145 843 189 846 220 852 248 851 299 863 349 863 384 876H0Z" fill="#6B9990" opacity=".25"/>
     <path d="M1080 808L1014 814 961 842 928 845 886 858 833 861 791 871 741 880H1080Z" fill="url(#boat-haze)"/>
     <path d="M1080 843L1031 847 986 860 942 859 909 871 860 874H1080Z" fill="#64877E" opacity=".25"/>
     <path d="M0 875C167 879 268 865 398 875S768 893 1080 871" fill="none" stroke="#F8FFF5" stroke-width="3" opacity=".48"/>
     <path d="M26 878L151 873 255 882 301 878M883 883L972 870 1080 873" fill="none" stroke="#FFF7EB" stroke-width="2.5" opacity=".62"/>
     <path d="M994 864L1009 863 1006 836 999 836Z M997 833H1007L1004 827H1000Z" fill="#688A80" opacity=".46"/>
     ''']
    for i in range(92):
        x=(59+197*i)%1080; y=877+(83*i)%526
        length=17+(i*19)%166
        move=8*math.sin(t*1.38+i*.89)
        q=(y-877)/526
        opacity=(.12+.12*(i%4)/3)*min(1,(1-q)*3)
        ink='#F9FFF5' if i%3 else '#407D7B'
        a.append(f'<path d="M{x+move:.2f} {y}q{length*.47:.2f} {-6-5*q:.2f} {length} {-2-6*q:.2f}" fill="none" stroke="{ink}" stroke-width="{1+2.2*q:.2f}" opacity="{opacity:.3f}" stroke-linecap="round"/>')
    for i in range(9):
        y=1135+33*i+9*math.sin(t*.8+i)
        a.append(f'<path d="M-40 {y:.2f}C182 {y+69:.2f} 321 {y-67:.2f} 556 {y-28:.2f}S800 {y+17:.2f} 1110 {y-93:.2f}" fill="none" stroke="#F8FFF5" stroke-width="2.1" opacity=".14"/>')
    return ''.join(a)

def wake(t, x,y,a,scale):
    """Attached at the transformed stern; foam fans behind the instantaneous heading."""
    ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
    def pt(s,n):
        return (x+scale*(s*ca-n*sa),y+scale*(s*sa+n*ca))
    def xy(s,n): return ' '.join(f'{v:.2f}' for v in pt(s,n))
    a=['<g>']
    a.append(f'<path d="M{xy(-208,87)}C{xy(-284,80)} {xy(-371,45)} {xy(-566,7)}L{xy(-552,155)}C{xy(-395,136)} {xy(-256,108)} {xy(-208,87)}Z" fill="url(#sea-foam)" opacity=".32"/>')
    for j in range(6):
        n=(j-2.5)*13
        shift=5*math.sin(t*2.0+j)
        a.append(f'<path d="M{xy(-214,84+n*.19)}C{xy(-284,88+n*.72+shift)} {xy(-365,87+n*1.49+shift)} {xy(-522+j*13,85+n*2.19+shift)}" fill="none" stroke="url(#sea-foam)" stroke-width="{4.5-abs(j-2.5)*.52}" opacity="{.65-abs(j-2.5)*.12:.2f}" stroke-linecap="round"/>')
    for j in range(21):
        life=((t*.68+j*.107)%1)
        if life<.06:continue
        n=(j%6-2.3)*13*life
        px,py=pt(-220-323*life,82+n+33*life)
        r=(1.3+j%4*.64)*(1-.6*life)
        a.append(f'<ellipse cx="{px:.2f}" cy="{py:.2f}" rx="{r*2.2:.2f}" ry="{r:.2f}" fill="#FFFDF0" opacity="{.56*(1-life):.3f}"/>')
    a.append(f'<path d="M{xy(241,-4)}Q{xy(239,40)} {xy(157,77)}" fill="none" stroke="#F8FFF5" stroke-width="3.8" opacity=".68" stroke-linecap="round"/>')
    return ''.join(a)+'</g>'
