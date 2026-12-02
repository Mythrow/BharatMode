from pathlib import Path
import ast, shutil, hashlib, json, sys
src=Path(sys.argv[1]); dest=Path(sys.argv[2]); dest.mkdir(parents=True,exist_ok=True)
def extract(file,names):
 s=(src/file).read_text(); lines=s.splitlines(keepends=True); ns=set(names); blocks=[]
 for n in ast.parse(s).body:
  if isinstance(n,ast.FunctionDef) and n.name in ns:
   start=min([n.lineno]+[d.lineno for d in n.decorator_list]);blocks.append(''.join(lines[start-1:n.end_lineno]));ns.remove(n.name)
 if ns:raise ValueError(ns)
 return '\n'.join(blocks)+'\n'
(dest/'__init__.py').write_text('''from .models import render, raw, names\n''')
shutil.copyfile(src/'art.py',dest/'art.py')
shutil.copyfile(src/'global-land.json',dest/'global-land.json')
s=(src/'globe_rotation.py').read_text().split("if __name__=='__main__':")[0];(dest/'globe_rotation.py').write_text(s)
# Split original base model and updated model functions; only relative imports changed.
(dest/'base.py').write_text('from .art import R,L,C,P,G,path,ease,mix\nimport math\nS="#aebfc0";D="#40545b";H="#e0e7e2";GUN="#223840"\n'+extract('rocket_art.py',['ellipse','rot','rocket','platform','factory']))
(dest/'space.py').write_text('from .art import R,L,C,P,G,path,ease,mix\nfrom .base import rocket,ellipse,rot\nfrom .globe_rotation import rotating_land\nimport math,functools\nH="#e1e8e6";S="#aebfc0";D="#40545b";GUN="#223840"\n'+extract('revised_art.py',['satellite','camera_state','cycle','factory','globe','orbits']).replace('from rocket_art import factory as original','from .base import factory as original'))
(dest/'engine.py').write_text('from .art import R,L,C,P,G,path,ease,mix\nfrom .base import ellipse\nimport math\n'+extract('engine_visual.py',['engine']))
