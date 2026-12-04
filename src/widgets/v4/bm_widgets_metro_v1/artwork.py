"""Original vector-based metro coach artwork; no source photography embedded."""
from functools import lru_cache
from PIL import Image
from .fastsvg import raster

@lru_cache(maxsize=8)
def coach(width=395, cabinet='cab'):
    coupling=cabinet=='trailer'
    nose='M15 27 Q18 18 39 18 H416 Q443 18 466 36 L480 56 V125 Q478 138 460 141 H25 Q11 141 10 129 L10 43 Q10 34 15 27 Z' if not coupling else 'M14 29 Q20 18 38 18 H461 Q477 18 480 34 V130 Q475 142 460 142 H28 Q10 141 10 126 V44 Q10 35 14 29 Z'
    items=[]
    for x in (43,161,279):
        items.append(f'<rect x="{x}" y="48" width="55" height="38" rx="7" fill="url(#glass)" stroke="#81989d" stroke-width="1.7"/><path d="M{x+5} 76 l46 -14 v9 l-46 12z" fill="#c9f4ef" opacity=".13"/><path d="M{x+4} 58 h45" stroke="#adcfce" opacity=".32"/><path d="M{x+8} 85 v-10 h7 v10 m13 0 v-8 h7 v8" fill="none" stroke="#45636a" stroke-width="1.2"/>')
    for x in (108,226,344):
        items.append(f'<rect x="{x}" y="42" width="43" height="80" rx="4" fill="url(#door)" stroke="#5b7479" stroke-width="1.6"/><rect x="{x+4}" y="51" width="16" height="38" rx="3" fill="url(#glass)"/><rect x="{x+23}" y="51" width="16" height="38" rx="3" fill="url(#glass)"/><path d="M{x+21.5} 44 V119 m-10 -14 h5 m11 0 h5" stroke="#667e82" stroke-width="1.2"/><path d="M{x+5} 120 h32" stroke="#ebf3ef" stroke-width="1.8"/>')
    for x in (69,370):
        items.append(f'<rect x="{x-15}" y="132" width="66" height="22" rx="5" fill="#263c45"/><path d="M{x-9} 144 h55" stroke="#88a3a7" stroke-width="2"/><circle cx="{x}" cy="152" r="13" fill="#17262d" stroke="#798f94" stroke-width="1.5"/><circle cx="{x+35}" cy="152" r="13" fill="#17262d" stroke="#798f94" stroke-width="1.5"/><circle cx="{x}" cy="152" r="5" fill="#b4c3bf"/><circle cx="{x+35}" cy="152" r="5" fill="#b4c3bf"/>')
    window='<path d="M397 38 H439 Q450 39 465 53 L475 72 H400 Q394 71 394 64 V45 Q394 39 397 38 Z" fill="url(#glass)" stroke="#748e94" stroke-width="2"/><path d="M433 38 L449 72" stroke="#a7c8cb" stroke-width="1.75"/><path d="M466 83 h9 m-13 6 h11" stroke="#f6f0bf" stroke-width="2.5" stroke-linecap="round"/><path d="M476 108 l-11 4 v13 h13" stroke="#9cb4b6" fill="none"/>' if not coupling else '<rect x="397" y="48" width="50" height="38" rx="6" fill="url(#glass)" stroke="#8ea2a5" stroke-width="2"/>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="500" height="165" viewBox="0 0 500 165">
    <defs>
    <linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#858f9a"/><stop offset=".16" stop-color="#f4f7f3"/><stop offset=".39" stop-color="#c5d0cf"/><stop offset=".74" stop-color="#edf2ed"/><stop offset="1" stop-color="#8b9c9e"/></linearGradient>
    <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#182b3b"/><stop offset=".48" stop-color="#2c5362"/><stop offset="1" stop-color="#193139"/></linearGradient>
    <linearGradient id="door" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#829393"/><stop offset=".18" stop-color="#dce3df"/><stop offset=".55" stop-color="#edf4ed"/><stop offset="1" stop-color="#9eacac"/></linearGradient>
    <clipPath id="body"><path d="{nose}"/></clipPath></defs>
    <path d="M28 135 H461 L453 151 H43 Z" fill="#334951" stroke="#748a8d" stroke-width="1.8"/>
    <path d="{nose}" fill="url(#steel)" stroke="#647d83" stroke-width="2.2"/>
    <path d="M20 24 Q48 11 105 11 H312 Q354 11 389 20 M27 29 H446" fill="none" stroke="#eef6f3" stroke-width="2"/>
    <path d="M73 11 h35 l5 -7 h70 l9 7 h95 l8 -7 h58 l12 12" stroke="#798e98" fill="none" stroke-width="3"/>
    <g clip-path="url(#body)"><path d="M6 95 H489" stroke="#163f50" stroke-width="10"/><path d="M6 102 H489" stroke="#278d8c" stroke-width="4"/><path d="M5 107 H490" stroke="#dce9e2" stroke-width="1.6"/><path d="M4 127 H490 M4 132 H490" stroke="#677e84" stroke-width="1.1"/></g>
    {''.join(items)}{window}
    <path d="M162 140 h63 v10 h-63 z m99 0 h56 v8 h-56z" fill="#536a73"/><path d="M472 140 h22 m-488 0 h18" stroke="#394e55" stroke-width="3" stroke-linecap="round"/>
    <path d="M20 34 v48 M30 36 h57 M267 31 h104" stroke="#f7fff8" opacity=".7" fill="none" stroke-width="1.6"/>
    </svg>'''
    return raster(svg,width,round(width*165/500),3)
