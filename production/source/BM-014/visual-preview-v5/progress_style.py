"""Draw fixed chapter progress using exported canonical progress.colors.
No renderer-local palette or fallback. RGB interior pixels are validated separately.
"""
import re
from PIL import Image, ImageDraw, ImageColor


def rgba(value):
    if re.fullmatch(r'#[0-9a-fA-F]{6}', value):
        return (*ImageColor.getrgb(value), 255)
    m = re.fullmatch(r'rgba\((\d+),(\d+),(\d+),(0(?:\.\d+)?|1(?:\.0+)?)\)', value)
    if not m:
        raise ValueError('Invalid progress color token: '+str(value))
    rgb = tuple(map(int, m.groups()[:3]))
    if not all(0 <= c <= 255 for c in rgb):
        raise ValueError('Invalid progress RGB')
    return (*rgb, round(float(m[4])*255))


def draw_progress(image, tokens, theme, starts, durations, time, frame_lead=0):
    # Missing keys deliberately raise; do not substitute an editorial accent.
    style = tokens['colors'][theme]
    fill, track = rgba(style['fill']), rgba(style['track'])
    if fill[3] != 255:
        raise ValueError('Chapter fill must be opaque')
    gutter, gap, height = (tokens[k] for k in ('gutter','gap','height'))
    count = len(durations)
    if count == 0 or len(starts) < count or any(d <= 0 for d in durations):
        raise ValueError('Invalid chapter timing')
    w = (image.width-2*gutter-gap*(count-1))/count
    y = image.height-tokens['bottom']-height
    if w <= 0:
        raise ValueError('Invalid progress geometry')
    r = height//2
    dr = ImageDraw.Draw(image)
    for j,d in enumerate(durations):
        x = gutter+j*(w+gap)
        left, right = round(x), round(x+w)
        if track[3] == 255:
            dr.rounded_rectangle((left,y,right,y+height),radius=r,fill=track)
        else:
            layer = Image.new('RGBA',(right-left+1,height+1))
            ImageDraw.Draw(layer).rounded_rectangle((0,0,right-left,height),radius=r,fill=track)
            image.alpha_composite(layer,(left,y))
        q = max(0,min(1,(time-starts[j]+frame_lead)/d))
        if q > 0:
            dr.rounded_rectangle((left,y,round(x+w*q),y+height),radius=min(r,w*q/2),fill=fill)
