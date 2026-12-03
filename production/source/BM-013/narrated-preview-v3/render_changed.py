from multiprocessing import get_context
from concurrent.futures import ProcessPoolExecutor
import json
from render_preview import render_segment,R,validate,O

if __name__=='__main__':
    (O/'progress-qa.json').write_text(json.dumps(validate(R.TKS)))
    with ProcessPoolExecutor(max_workers=4,mp_context=get_context('fork')) as pool:
        for r in pool.map(render_segment,[1,2,4,5]):
            print('Scene / Frames / Checkpoints',r,flush=True)
