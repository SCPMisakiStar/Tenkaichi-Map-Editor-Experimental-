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
	F=len(A)//TRAMA;G=np.zeros(F*MUESTRAS,dtype=np.int16);C=H=_A;D=0
	for M in range(F):
		base=M*TRAMA;I=A[base];E,N=I>>4&15,I&15;J=A[base+1]
		if J==FIN_REPRODUCCION:break
		if E>4:E=0
		O,P=COEF[E]
		for K in range(MUESTRAS):
			L=A[base+2+(K>>1)];Q=L&15 if K%2==0 else L>>4&15;B=Q<<12
			if B&32768:B-=65536
			B=(B>>N)+C*O+H*P;H,C=C,B;G[D]=int(max(-32768,min(32767,round(B))));D+=1
		if J==FIN_FLUJO:break
	return G[:D]
def _mejor_predictor(bloque,s1,s2):
	D,A=0,_B
	for p in range(5):
		G,H=COEF[p];C,E=s1,s2;B=_A
		for F in bloque:I=F-C*G-E*H;B=max(B,abs(I));E,C=C,F
		if A is _B or B<A:D,A=p,B
		if A<7.:return 0,_A
	return D,A
def _shift_para(pico):
	A=0
	while A<12 and pico*(1<<A+1)<=28672.:A+=1
	return A
def codificar(pcm,bucle=False):
	B=np.asarray(pcm,dtype=np.float64);B=np.clip(B,-30720,30719);K=-len(B)%MUESTRAS
	if K:B=np.concatenate([B,np.zeros(K)])
	P=B.reshape(-1,MUESTRAS);A=[];C=F=_A
	for L in P:
		G,Q=_mejor_predictor(L,C,F);D=_shift_para(Q);R,S=COEF[G];H=[]
		for T in L:M=C*R+F*S;E=int(round((T-M)*(1<<D)/4096.));E=max(-8,min(7,E));H.append(E&15);U=max(-32768.,min(32767.,(E<<12>>D)+M));F,C=C,U
		N=bytearray(14)
		for I in range(0,MUESTRAS,2):N[I>>1]=H[I]|H[I+1]<<4
		A.append(bytes((G<<4|D,0))+bytes(N))
	if not A:A.append(bytes(TRAMA))
	if bucle and len(A)>=2:
		A[0]=A[0][:1]+bytes((6,))+A[0][2:]
		for J in range(1,len(A)):A[J]=A[J][:1]+bytes((2,))+A[J][2:]
		A[-1]=A[-1][:1]+bytes((3,))+A[-1][2:]
	else:O=A[-1];A[-1]=O[:1]+bytes((FIN_FLUJO,))+O[2:];A.append(bytes((G<<4|D,))+TRAMA_FINAL)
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
	B=max(1,int(round(len(A)*a/de)));C=np.linspace(0,len(A)-1,B);return np.interp(C,np.arange(len(A)),np.asarray(A,dtype=np.float64))
