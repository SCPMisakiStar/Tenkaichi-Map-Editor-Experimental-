_E='sin CLUT: color directo, no soportado'
_D=False
_C='uint8'
_B=1.
_A=None
PSP_ALPHA=True
from.idioma import t as _tr
VISIBLE=8
PESO=_B,_B,_B,2.
def _medir(px,c,peso):
	import numpy as C
	if len(c)<2:return-_B,0
	A=px[c];ext=(A.max(0)-A.min(0))*peso;B=int(C.argmax(ext));return float(ext[B]),B
def _alfa_parcial(px):import numpy as B;A=px[:,3];return bool(((A>=VISIBLE)&(A<250)).mean()>.02)
def _premultiplicar(px):m=px.copy();m[:,:3]*=px[:,3:4]*(_B/255.);return m
def _despremultiplicar(pal):A=pal;import numpy as B;C=B.maximum(A[:,3:4],float(VISIBLE))*(_B/255.);out=A.copy();out[:,:3]=A[:,:3]/C;return B.clip(out,.0,255.)
def _paleta(px,n):
	B=px;import numpy as A;G=A.asarray(PESO,dtype=A.float32);H=A.arange(len(B),dtype=A.int64);C=[H];D=[_medir(B,H,G)]
	while len(C)<n:
		E=max(range(len(C)),key=lambda i:D[i][0]);ancho,L=D[E]
		if ancho<=.0:break
		I=C.pop(E);D.pop(E);F=I[A.argsort(B[I,L],kind='stable')];J=len(F)//2
		for K in(F[:J],F[J:]):C.append(K);D.append(_medir(B,K,G))
	return A.asarray([B[A].mean(0)for A in C],dtype=A.float32)
def _asignar(px,pal):
	import numpy as A;C=A.asarray(PESO,dtype=A.float32);p=(pal*C).astype(A.float32);D=(p*p).sum(1);out=A.empty(len(px),dtype=A.int32);D*=.5
	for B in range(0,len(px),65536):F=(px[B:B+65536]*C).astype(A.float32);E=F@p.T;E-=D;out[B:B+65536]=E.argmax(1)
	return out
FUERZA_DIFUSA=.8
def asignar_difuso(px,pal,w,h,fuerza=FUERZA_DIFUSA):
	import numpy as B;F=B.asarray(PESO,dtype=B.float32);p=(pal*F).astype(B.float32);K=(p*p).sum(1)*.5;G=px.reshape(h,w,4).astype(B.float32).copy();out=B.empty((h,w),dtype=B.int32)
	for C in range(h):
		H=G[C];D=G[C+1]if C+1<h else _A
		for A in range(w):
			I=H[A];J=int((I*F@p.T-K).argmax());out[C,A]=J;E=(I-pal[J])*fuerza
			if A+1<w:H[A+1]+=E*.4375
			if D is not _A:
				if A:D[A-1]+=E*.1875
				D[A]+=E*.3125
				if A+1<w:D[A+1]+=E*.0625
	return out.reshape(-1)
def _plano(a):A=a[:,:,3:4]/255.;return a[:,:,:3]*A+128.*(_B-A)
def _error_suave(a,b,w,h):
	import numpy as A;from PIL import Image as C,ImageFilter as D
	def E(x):B=C.fromarray(A.clip(_plano(x.reshape(h,w,4)),0,255).astype(_C));return A.asarray(B.filter(D.GaussianBlur(2.)),dtype=A.float32)
	B=A.asarray(C.fromarray(a.reshape(h,w,4)[:,:,3].astype(_C)).filter(D.GaussianBlur(2.)),dtype=A.float32)[...,_A];B=B/255.+.05;F=A.abs(E(a)-E(b))*B;return float(F.sum()/max(1e-06,B.sum()*3.))
def elegir_difuso(px,pal,idx,w,h):
	C=pal;B=idx;A=px;import numpy as D
	if len(C)>16 or w*h<64:return B
	F=A if len(A)<=65536 else A[::len(A)//65536+1]
	if len(D.unique(F.astype(D.int32),axis=0))<=4*len(C):return B
	p=C.astype(D.float32);E=asignar_difuso(A,p,w,h);return E if _error_suave(A,p[E],w,h)<_error_suave(A,p[B],w,h)else B
def quantize(img_rgba,n_colors,pasadas=3,solo_visibles=_D,difuso=True):
	I=img_rgba;import numpy as B;A=B.asarray(I.convert('RGBA'),dtype=B.float32).reshape(-1,4);G=A[:,3]>0;E=0
	if solo_visibles:H=A[:,3]>=VISIBLE;E=1 if H.any()and not H.all()else 0;D=A[H]if H.any()else A
	else:
		if G.any()and not G.all():A=A.copy();A[~G,:3]=A[G,:3].mean(0)
		D=A
	if len(D)>131072:O=len(D)//131072+1;D=D[::O]
	def J(premul):
		G=premul;base=_premultiplicar(A)if G else A;K=_premultiplicar(D)if G else D;C=_paleta(K,max(1,n_colors-E))
		if E:C=B.concatenate([B.zeros((1,4),dtype=B.float32),C],0)
		F=_asignar(base,C)
		for M in range(pasadas):
			J=B.bincount(F,minlength=len(C)).astype(B.float32);L=B.stack([B.bincount(F,weights=base[:,A],minlength=len(C))for A in range(4)],1).astype(B.float32);H=J>0;I=C.copy();I[H]=L[H]/J[H][:,_A]
			if E:I[0]=.0
			C=I;F=_asignar(base,C)
		if G:
			C=_despremultiplicar(C)
			if E:C[0]=.0
			F=_asignar(A,C)
		return F,C
	F,C=J(_D)
	if _alfa_parcial(A):
		K,L=I.size;M,N=J(True)
		if _error_suave(A,N[M],K,L)<_error_suave(A,C[F],K,L):F,C=M,N
	C=B.clip(B.rint(C),0,255).astype(B.int32)
	if difuso:P,Q=I.size;F=elegir_difuso(A,C.astype(B.float32),F,P,Q)
	return F,C
def encode(img_rgba,n_colors,bpp,psp_alpha=PSP_ALPHA,solo_visibles=_D):
	J=img_rgba;B=n_colors;D,E=J.size;F,G=8,32 if bpp==4 else 16;N=not(D%G or E%F);C,K=quantize(J,B,solo_visibles=solo_visibles);L=bytearray(B*4)
	for H in range(min(B,len(K))):
		O,P,Q,I=(int(A)for A in K[H])
		if psp_alpha:I=min(128,(I*128+127)//255)
		L[H*4:H*4+4]=bytes((O,P,Q,I))
	C=C.reshape(E,D)
	if N:R=C.reshape(E//F,F,D//G,G);A=R.transpose(0,2,1,3).reshape(-1)
	else:A=C.reshape(-1)
	if bpp==4:A=A&15;M=(A[0::2]|A[1::2]<<4).astype(_C)
	else:M=(A%max(1,B)).astype(_C)
	return bytes(M.tobytes()),bytes(L)
def raw_buffers(map_data,tex):
	A=map_data;C=A[tex.pix_off:tex.pix_off+tex.pix_size];B=b''
	if tex.n_colors:B=A[tex.clut_off:tex.clut_off+tex.clut_size]
	return C,B
def expected_pix_size(tex):
	if tex.n_colors==16:return tex.width*tex.height//2
	if tex.n_colors==256:return tex.width*tex.height
def check(tex,map_len):
	C=map_len;A=[];B=expected_pix_size(tex)
	if B is not _A and B!=tex.pix_size:A.append(f"tamano de pixeles {tex.pix_size} != {B}")
	if tex.pix_off+tex.pix_size>C:A.append('pixeles fuera del archivo')
	if tex.n_colors and tex.clut_off+tex.clut_size>C:A.append('CLUT fuera del archivo')
	if tex.n_colors not in(16,256):A.append(f"nColores inesperado ({tex.n_colors})")
	return A
def decode(map_data,tex):
	if not tex.n_colors:return _A,_E
	A,B=raw_buffers(map_data,tex);C=4 if tex.n_colors<=16 else 8
	try:from..tools.tex_viewer import _render as D;return D(A,B,tex.width,tex.height,PSP_ALPHA,C),_A
	except Exception as E:return _A,str(E)
def decode_4bpp(map_data,tex):
	if not tex.n_colors:return _A,_E
	A,B=raw_buffers(map_data,tex)
	try:from..tools.tex_viewer import _render as C;return C(A,B[:64],tex.width,tex.height,PSP_ALPHA,4),_A
	except Exception as D:return _A,str(D)
def replace(map_data,tex,img):
	A=img
	if A.size!=(tex.width,tex.height):raise ValueError(_tr('la imagen debe ser de {0}x{1}, no {2}x{3}').format(tex.width,tex.height,A.size[0],A.size[1]))
	if tex.n_colors not in(16,256):raise ValueError(_tr('paleta no soportada ({0} colores)').format(tex.n_colors))
	D=4 if tex.n_colors<=16 else 8;B,C=encode(A.convert('RGBA'),tex.n_colors,D,PSP_ALPHA)
	if len(B)!=tex.pix_size:raise ValueError(_tr('los pixeles ocupan {0} y deben ocupar {1}').format(len(B),tex.pix_size))
	if len(C)!=tex.clut_size:raise ValueError(_tr('la paleta ocupa {0} y debe ocupar {1}').format(len(C),tex.clut_size))
	out=bytearray(map_data);out[tex.pix_off:tex.pix_off+len(B)]=B;out[tex.clut_off:tex.clut_off+len(C)]=C;return bytes(out)
