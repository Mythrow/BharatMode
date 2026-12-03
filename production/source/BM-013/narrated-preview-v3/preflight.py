from render_preview import *
from PIL import Image, ImageDraw
samples={1:[0,70,145,230,325,479],2:[0,70,103,180,396,518],4:[0,24,72,199,229,320],5:[0,24,78,161,194,439]}
board=Image.new('RGB',(216*6,410*4),'#283039')
d=ImageDraw.Draw(board)
errors=[]
for row,(i,F) in enumerate(samples.items()):
 for col,k in enumerate(F):
  f=Frame(i,k/60,True)
  pic=f.run()
  try: evidence=sample_check(f,k+S[i]['startFrame'])
  except AssertionError as e:errors.append((i+1,k,str(e)))
  board.paste(pic.resize((216,384),Image.Resampling.LANCZOS),(col*216,row*410))
  d.text((col*216+8,row*410+387),f'Scene {i+1}   {k/60:.2f}s',fill='white')
board.save(O/'preflight.jpg',quality=95)
for err in errors:print(err)
raise SystemExit(bool(errors))
