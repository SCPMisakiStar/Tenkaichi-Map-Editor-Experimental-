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
	for A in range(count):B,C,D,E=data[54+4*A:58+4*A];out.append((D,C,B))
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
	out=bytearray(data);offset=struct.unpack_from('<I',out,10)[0];E=struct.unpack_from('<i',out,22)[0];A=list(np.asarray(grid,dtype=np.uint8))
	if E>0:A=A[::-1]
	C=SIDE//2
	for(F,D)in enumerate(A):
		base=offset+C*F
		for B in range(C):out[base+B]=(int(D[2*B])&15)<<4|int(D[2*B+1])&15
	return bytes(out)
def counts(grid):A,B=np.unique(np.asarray(grid),return_counts=True);return{int(A):int(B)for(A,B)in zip(A,B)}
def world_to_cell(x,z,step=STEP,origin=ORIGIN):A=origin;B=int(math.floor((x-A[0])/step));C=SIDE-1-int(math.floor((z-A[1])/step));return B,C
def cell_to_world(col,fila,step=STEP,origin=ORIGIN):B=origin;A=step;C=B[0]+col*A;D=B[1]+(SIDE-1-fila)*A;return C,D,C+A,D+A
