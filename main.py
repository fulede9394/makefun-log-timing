# Sum every took=<digits>ms timing in the handed-over log.
import os,re,glob
g=os.getenv
src=glob.glob(g('MAKEFUN_INPUT_DIR','/input')+'/*.in')[0]
# raw bytes: CRLF and embedded mytook= need no special care
total=sum(map(int,re.findall(rb'took=(\d+)ms',open(src,'rb').read())))
out=g('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(out,exist_ok=True)
open(out+'/'+src.rsplit('/',1)[1][:-3]+'.out','w').write(f'{total}\n')
