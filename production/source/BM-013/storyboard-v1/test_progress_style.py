"""Raster checks through the actual progress drawing function used by the episode."""
import copy,json
from pathlib import Path
from PIL import Image,ImageColor
from progress_style import draw_progress


def validate(tokens):
    # Fixed acceptance values protect against changes to the token authority itself.
    expected = {'midnight':('#E8752E','#3B464F'),'ivory':('#E8752E','#D9D4CF'),'saffron':('#FFF7EB','rgba(11,16,24,0.24)')}
    p=tokens['progress']; W=tokens['canvas']['width'];H=tokens['canvas']['height']
    assert set(p['colors'])==set(expected)
    rows=[]; y=H-p['bottom']-p['height']+p['height']//2
    for theme,(fill,track) in expected.items():
        assert p['colors'][theme]=={'fill':fill,'track':track}
        bg=ImageColor.getrgb(tokens['themes'][theme]['bg']); fc=ImageColor.getrgb(fill)
        tc=ImageColor.getrgb(track) if track.startswith('#') else tuple(round(c*194/255+a*61/255) for c,a in zip(bg,(11,16,24)))
        for state,q in [('empty',0),('partial',.5),('complete',1)]:
            image=Image.new('RGBA',(W,H),(*bg,255))
            draw_progress(image,p,theme,[0],[1],q)
            pixels=[image.getpixel((x,y))[:3] for x in (200,880)]
            want=[tc,tc] if state=='empty' else [fc,tc] if state=='partial' else [fc,fc]
            assert pixels==want,(theme,state,pixels,want)
            rows.append({'theme':theme,'state':state,'interiorRGB':pixels,'expectedRGB':want})
    # Verify translucent track is composited over a different real underlying color, not the base theme.
    bg=(120,90,60);image=Image.new('RGBA',(W,H),(*bg,255));draw_progress(image,p,'saffron',[0],[1],0)
    want=tuple(round(c*194/255+a*61/255) for c,a in zip(bg,(11,16,24)))
    assert image.getpixel((200,y))[:3]==want
    # Invalid or missing token sets fail, rather than silently falling back.
    for bad,theme in [(p,'unknown'),({k:v for k,v in p.items() if k!='colors'},'ivory')]:
        try:draw_progress(image,bad,theme,[0],[1],0)
        except KeyError:pass
        else:raise AssertionError('Missing or unknown colors accepted')
    return {'themeStateChecks':rows,'alternateUnderlyingColorPassed':True,'invalidInputsRejected':2}

if __name__=='__main__':
    print(json.dumps(validate(json.loads((Path(__file__).parent/'tokens.json').read_text())),indent=2))
