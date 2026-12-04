"""Source-only candidate review adapter. No approved-production path here."""
import json,math
from pathlib import Path
from . import organics as food, expansion as a, takeoff as jet, health, metrics, index_graphics as hdi

# Stable default configurations. Review time is unmodified except where a
# source method is sampled over a different isolated panel duration.
VIEWS={
 'larva':(-173,-65,346,130),'rearing-cutaway':(-302,-92,604,251),
 'material-layer':(-330,-112,660,269),'output-bowl':(-163,-66,326,169),
 'material-pile':(-152,-112,304,210),'waste-fill':(-166,-180,332,360),
 'process-flow':(-45,-52,432,105),'produce-market':(-179,-143,358,282),
 'processing-plant':(-185,-145,370,291),'crop-field':(-190,-105,378,246),
 'fish-pond':(-189,-98,377,219),'jet-takeoff':(213,574,762,303),
 'garden-terminal':(-410,-229,832,404),'terminal-expansion':(94,750,859,355),
 'terminal-services':(42,700,955,500),'capacity-fill':(125,853,830,491),
 'baseline-fill':(120,770,840,119),'testing-columns':(140,755,800,450),
 'care-path':(146,779,822,310),'target-rows':(125,799,830,568),
 'observed-line-chart':(97,710,886,619),'opening-threshold':(104,1079,872,152),
 'component-reveals':(137,692,803,179),'comparison-arrow':(428,1168,224,100),
 'threshold-marker':(104,1006,872,142)
}
_IVORY={'terminal-services','observed-line-chart','threshold-marker'}
_ORIGINAL=json.loads(Path(__file__).with_name('brand_tokens.json').read_text())
def required_theme(entry): return 'ivory' if entry in _IVORY else 'midnight'
def render(entry,t,tokens,theme):
    if entry not in VIEWS:raise KeyError(entry)
    if not isinstance(t,(int,float)) or not math.isfinite(t) or not 0<=t<8:raise ValueError('local time must be in [0,8)')
    if theme!=required_theme(entry):raise ValueError('only the tested source palette is available')
    b,th=tokens['brand'],tokens['themes'][theme]
    if b!=_ORIGINAL['brand'] or th!=_ORIGINAL['themes'][theme]:
        raise ValueError('palette differs from the source-tested canonical tokens')
    q=min(1,t/4)
    calls={
      'larva':lambda:food.larva(t,0,0),
      'rearing-cutaway':lambda:food.container_cut(t,0,0,q=q),
      'material-layer':lambda:food.material(t,0,0,q=q),
      'output-bowl':lambda:food.bowl(t,0,0,1,'larva',1),
      'material-pile':lambda:food.pile(t,0,0,1,'veg'),
      'waste-fill':lambda:food.bin_metric(0,0,1,1-.941*q,b['primary']),
      'process-flow':lambda:food.flow(0,0,320,0,t,.12,th['teal']),
      'produce-market':lambda:food.market(0,0),
      'processing-plant':lambda:food.plant_factory(t,0,0,1),
      'crop-field':lambda:food.field(t,0,0,1),
      'fish-pond':lambda:food.pond(t,0,0,1),
      'jet-takeoff':lambda:jet.opening_jet(min(t,365/60),365/60,b)[0],
      'garden-terminal':lambda:a.terminal_existing(t,b,0,0,1,True),
      'terminal-expansion':lambda:a.extension_assembly(t,480/60,b),
      'terminal-services':lambda:a.expanded_services(t*519/480,519/60,{'duct':6.196,'data':7.301},b),
      'capacity-fill':lambda:metrics.capacity(t,b,th)[0],
      'baseline-fill':lambda:metrics.baseline(t,b,th),
      'care-path':lambda:health.care(t,th,b),
      'testing-columns':lambda:metrics.columns(t,b,th)[0],
      'target-rows':lambda:metrics.target_rows(t,b,th)[0],
    }
    view=VIEWS[entry]
    if entry in calls:return calls[entry](),view
    if entry=='observed-line-chart':method,local='chart',t*1.30
    elif entry=='opening-threshold':method,local='opening',min(6.64,t*.85)
    elif entry=='component-reveals':method,local='components',min(3.95,t*.61)
    elif entry=='comparison-arrow':method,local='components',6.25+t*.43
    else:method,local='closing',t*1.06
    layer,_=hdi.render(method,local,th,b)
    x,y,w,h=view
    return layer.crop((x,y,x+w,y+h)),view
