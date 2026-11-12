_B=None
_A=.0
import struct,numpy as np
TRAMA=16
MUESTRAS=28
FIN_FLUJO=1
FIN_REPRODUCCION=7
COEF=(_A,_A),(.9375,_A),(1.796875,-.8125),(1.53125,-.859375),(1.90625,-.9375)
TRAMA_FINAL=bytes((7,))+bytes((119,)*14)
TRAMA_MUDA=bytes(TRAMA)
def decodificar(datos,saltar_muda=False):
	A=bytes(datos)
	if saltar_muda and len(A)>=TRAMA:A=A[TRAMA:]
	n=len(A)//TRAMA;C=np.zeros(n*MUESTRAS,dtype=np.int16);B=D=_A;total=0
	for i in range(n):
		base=i*TRAMA;E=A[base];pred,G=E>>4&15,E&15;F=A[base+1]
		if F==FIN_REPRODUCCION:break
		if pred>4:pred=0
		H,I=COEF[pred]
		for k in range(MUESTRAS):
			b=A[base+2+(k>>1)];J=b&15 if k%2==0 else b>>4&15;v=J<<12
			if v&32768:v-=65536
			v=(v>>G)+B*H+D*I;D,B=B,v;C[total]=int(max(-32768,min(32767,round(v))));total+=1
		if F==FIN_FLUJO:break
	return C[:total]
def _mejor_predictor(bloque,s1,s2):
	D,A=0,_B
	for p in range(5):
		F,G=COEF[p];C,E=s1,s2;B=_A
		for x in bloque:r=x-C*F-E*G;B=max(B,abs(r));E,C=C,x
		if A is _B or B<A:D,A=p,B
		if A<7.:return 0,_A
	return D,A
def _shift_para(pico):
	A=0
	while A<12 and pico*(1<<A+1)<=28672.:A+=1
	return A
def codificar(pcm,bucle=False):
	x=np.asarray(pcm,dtype=np.float64);x=np.clip(x,-30720,30719);F=-len(x)%MUESTRAS
	if F:x=np.concatenate([x,np.zeros(F)])
	K=x.reshape(-1,MUESTRAS);A=[];B=D=_A
	for G in K:
		pred,L=_mejor_predictor(G,B,D);C=_shift_para(L);M,N=COEF[pred];E=[]
		for O in G:H=B*M+D*N;q=int(round((O-H)*(1<<C)/4096.));q=max(-8,min(7,q));E.append(q&15);P=max(-32768.,min(32767.,(q<<12>>C)+H));D,B=B,P
		I=bytearray(14)
		for k in range(0,MUESTRAS,2):I[k>>1]=E[k]|E[k+1]<<4
		A.append(bytes((pred<<4|C,0))+bytes(I))
	if not A:A.append(bytes(TRAMA))
	if bucle and len(A)>=2:
		A[0]=A[0][:1]+bytes((6,))+A[0][2:]
		for i in range(1,len(A)):A[i]=A[i][:1]+bytes((2,))+A[i][2:]
		A[-1]=A[-1][:1]+bytes((3,))+A[-1][2:]
	else:J=A[-1];A[-1]=J[:1]+bytes((FIN_FLUJO,))+J[2:];A.append(bytes((pred<<4|C,))+TRAMA_FINAL)
	return TRAMA_MUDA+b''.join(A)
def leer_wav(ruta):
	with open(ruta,'rb')as G:crudo=G.read()
	if crudo[:4]!=b'RIFF'or crudo[8:12]!=b'WAVE':raise ValueError('no es un WAV')
	pos=12;A=frecuencia=E=_B;B=b''
	while pos+8<=len(crudo):
		etiqueta=crudo[pos:pos+4];C=struct.unpack_from('<I',crudo,pos+4)[0];D=crudo[pos+8:pos+8+C]
		if etiqueta==b'fmt ':
			H,A,frecuencia=struct.unpack_from('<HHI',D,0);E=struct.unpack_from('<H',D,14)[0]
			if H not in(1,65534)or E!=16:raise ValueError('el WAV debe ser PCM de 16 bits')
		elif etiqueta==b'data':B=D
		pos+=8+C+(C&1)
	if A is _B or not B:raise ValueError('el WAV no tiene datos')
	F=np.frombuffer(B[:len(B)//(2*A)*2*A],dtype='<i2').reshape(-1,A);I=F.mean(axis=1)if A>1 else F[:,0].astype(np.float64);return I.astype(np.float64),int(frecuencia)
def escribir_wav(ruta,pcm,frecuencia):
	A=np.asarray(pcm,dtype='<i2').tobytes();B=b'RIFF'+struct.pack('<I',36+len(A))+b'WAVE';B+=b'fmt '+struct.pack('<IHHIIHH',16,1,1,int(frecuencia),int(frecuencia)*2,2,16);B+=b'data'+struct.pack('<I',len(A))
	with open(ruta,'wb')as C:C.write(B+A)
def remuestrear(pcm,de,a):
	A=pcm
	if de==a or len(A)==0:return np.asarray(A,dtype=np.float64)
	n=max(1,int(round(len(A)*a/de)));B=np.linspace(0,len(A)-1,n);return np.interp(B,np.arange(len(A)),np.asarray(A,dtype=np.float64))
