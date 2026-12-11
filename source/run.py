from pathlib import Path as P
from collections import Counter
import subprocess,json,glob,concurrent.futures
count=Counter();labs={}
for raw in P('labs').read_text().strip().split('\n@\n'):
 header,code=raw.split('\n',1)
 key,title=header.split(' ',1);count[key]+=1
 name=key.replace('.','-')+'-%02d'%count[key]
 title,note,inp,*_=title.split('|')+['']
 pre,_,body=code.rpartition('~\n')
 src=pre+'फलन मुख्य() -> शून्य {\n'+'\n'.join('    '+l for l in body.strip().splitlines())+'\n}\n'
 path=P('examples/'+name+'.bhash')
 labs[name]=[title,note,inp,src]
 if not path.exists() or path.read_text()!=src:
  path.write_text(src);P('results/'+name+'.txt').unlink(missing_ok=True)
P('labs.json').write_text(json.dumps(labs,ensure_ascii=False))
def run(name):
 out=P('results/'+name+'.txt')
 if out.exists():return
 p=subprocess.run(['java','-XX:TieredStopAtLevel=1','-jar','compiler.jar','run',str(P('examples/'+name+'.bhash').absolute()),'--target','jvm'],input=labs[name][2].replace(',','\n')+'\n',text=True,capture_output=True,timeout=150,cwd='.')
 if p.returncode: raise RuntimeError(name + p.stderr)
 else:out.write_text(p.stdout)
with concurrent.futures.ThreadPoolExecutor(2) as ex:list(ex.map(run,labs))
