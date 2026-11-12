import math,struct,numpy as np
HEADER=94
SIDE=64
STEP=1e2
ORIGIN=.0,.0
SPAN=SIDE*STEP
MAPS=(0,'Yermo'),(1,'Zona rocosa'),(2,'Isla'),(3,'Ciudad en ruinas'),(4,'Namek, tierra'),(5,'Namek, aldea'),(6,'Namek destruido'),(7,'Carretera montañosa'),(8,'Estadio de Cell'),(9,'Mundo Kaioshin')
NAMES=dict(MAPS)
def valid(data):
	if len(data)<HEADER+2048 or data[:2]!=b'BM':return False
	ancho,A,C,B=struct.unpack_from('<iiHH',data,18);return ancho==SIDE and abs(A)==SIDE and B==4
def palette(data):
	count=struct.unpack_from('<I',data,46)[0]or 16;out=[]
	for i in range(count):b,g,r,A=data[54+4*i:58+4*i];out.append((r,g,b))
	return out
def parse(data):
	if not valid(data):return
	offset=struct.unpack_from('<I',data,10)[0];E=struct.unpack_from('<i',data,22)[0];C=SIDE//2;A=[]
	for F in range(SIDE):
		base=offset+C*F;crudo=data[base:base+C];B=[]
		for D in crudo:B.append(D>>4);B.append(D&15)
		A.append(B)
	if E>0:A.reverse()
	return np.asarray(A,dtype=np.uint8)
def build(data,grid):
	out=bytearray(data);offset=struct.unpack_from('<I',out,10)[0];D=struct.unpack_from('<i',out,22)[0];A=list(np.asarray(grid,dtype=np.uint8))
	if D>0:A=A[::-1]
	B=SIDE//2
	for(E,C)in enumerate(A):
		base=offset+B*E
		for i in range(B):out[base+i]=(int(C[2*i])&15)<<4|int(C[2*i+1])&15
	return bytes(out)
def counts(grid):A,B=np.unique(np.asarray(grid),return_counts=True);return{int(v):int(A)for(v,A)in zip(A,B)}
def world_to_cell(x,z,step=STEP,origin=ORIGIN):col=int(math.floor((x-origin[0])/step));A=SIDE-1-int(math.floor((z-origin[1])/step));return col,A
def cell_to_world(col,fila,step=STEP,origin=ORIGIN):A=origin[0]+col*step;B=origin[1]+(SIDE-1-fila)*step;return A,B,A+step,B+step
