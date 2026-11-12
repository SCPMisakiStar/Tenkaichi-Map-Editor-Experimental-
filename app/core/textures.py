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
	import numpy as np
	if len(c)<2:return-_B,0
	A=px[c];ext=(A.max(0)-A.min(0))*peso;B=int(np.argmax(ext));return float(ext[B]),B
def _alfa_parcial(px):import numpy as np;a=px[:,3];return bool(((a>=VISIBLE)&(a<250)).mean()>.02)
def _premultiplicar(px):m=px.copy();m[:,:3]*=px[:,3:4]*(_B/255.);return m
def _despremultiplicar(pal):A=pal;import numpy as np;a=np.maximum(A[:,3:4],float(VISIBLE))*(_B/255.);out=A.copy();out[:,:3]=A[:,:3]/a;return np.clip(out,.0,255.)
def _paleta(px,n):
	A=px;import numpy as np;F=np.asarray(PESO,dtype=np.float32);G=np.arange(len(A),dtype=np.int64);B=[G];C=[_medir(A,G,F)]
	while len(B)<n:
		D=max(range(len(B)),key=lambda i:C[i][0]);ancho,K=C[D]
		if ancho<=.0:break
		H=B.pop(D);C.pop(D);E=H[np.argsort(A[H,K],kind='stable')];I=len(E)//2
		for J in(E[:I],E[I:]):B.append(J);C.append(_medir(A,J,F))
	return np.asarray([A[B].mean(0)for B in B],dtype=np.float32)
def _asignar(px,pal):
	import numpy as np;A=np.asarray(PESO,dtype=np.float32);p=(pal*A).astype(np.float32);B=(p*p).sum(1);out=np.empty(len(px),dtype=np.int32);B*=.5
	for i in range(0,len(px),65536):D=(px[i:i+65536]*A).astype(np.float32);C=D@p.T;C-=B;out[i:i+65536]=C.argmax(1)
	return out
FUERZA_DIFUSA=.8
def asignar_difuso(px,pal,w,h,fuerza=FUERZA_DIFUSA):
	import numpy as np;B=np.asarray(PESO,dtype=np.float32);p=(pal*B).astype(np.float32);D=(p*p).sum(1)*.5;buf=px.reshape(h,w,4).astype(np.float32).copy();out=np.empty((h,w),dtype=np.int32)
	for y in range(h):
		C=buf[y];A=buf[y+1]if y+1<h else _A
		for x in range(w):
			v=C[x];k=int((v*B@p.T-D).argmax());out[y,x]=k;err=(v-pal[k])*fuerza
			if x+1<w:C[x+1]+=err*.4375
			if A is not _A:
				if x:A[x-1]+=err*.1875
				A[x]+=err*.3125
				if x+1<w:A[x+1]+=err*.0625
	return out.reshape(-1)
def _plano(a):A=a[:,:,3:4]/255.;return a[:,:,:3]*A+128.*(_B-A)
def _error_suave(a,b,w,h):
	import numpy as np;from PIL import Image as B,ImageFilter as C
	def D(x):A=B.fromarray(np.clip(_plano(x.reshape(h,w,4)),0,255).astype(_C));return np.asarray(A.filter(C.GaussianBlur(2.)),dtype=np.float32)
	A=np.asarray(B.fromarray(a.reshape(h,w,4)[:,:,3].astype(_C)).filter(C.GaussianBlur(2.)),dtype=np.float32)[...,_A];A=A/255.+.05;E=np.abs(D(a)-D(b))*A;return float(E.sum()/max(1e-06,A.sum()*3.))
def elegir_difuso(px,pal,idx,w,h):
	C=pal;B=idx;A=px;import numpy as np
	if len(C)>16 or w*h<64:return B
	E=A if len(A)<=65536 else A[::len(A)//65536+1]
	if len(np.unique(E.astype(np.int32),axis=0))<=4*len(C):return B
	p=C.astype(np.float32);D=asignar_difuso(A,p,w,h);return D if _error_suave(A,p[D],w,h)<_error_suave(A,p[B],w,h)else B
def quantize(img_rgba,n_colors,pasadas=3,solo_visibles=_D,difuso=True):
	G=img_rgba;import numpy as np;A=np.asarray(G.convert('RGBA'),dtype=np.float32).reshape(-1,4);F=A[:,3]>0;D=0
	if solo_visibles:visible=A[:,3]>=VISIBLE;D=1 if visible.any()and not visible.all()else 0;C=A[visible]if visible.any()else A
	else:
		if F.any()and not F.all():A=A.copy();A[~F,:3]=A[F,:3].mean(0)
		C=A
	if len(C)>131072:M=len(C)//131072+1;C=C[::M]
	def H(premul):
		F=premul;base=_premultiplicar(A)if F else A;J=_premultiplicar(C)if F else C;B=_paleta(J,max(1,n_colors-D))
		if D:B=np.concatenate([np.zeros((1,4),dtype=np.float32),B],0)
		E=_asignar(base,B)
		for L in range(pasadas):
			I=np.bincount(E,minlength=len(B)).astype(np.float32);K=np.stack([np.bincount(E,weights=base[:,A],minlength=len(B))for A in range(4)],1).astype(np.float32);G=I>0;H=B.copy();H[G]=K[G]/I[G][:,_A]
			if D:H[0]=.0
			B=H;E=_asignar(base,B)
		if F:
			B=_despremultiplicar(B)
			if D:B[0]=.0
			E=_asignar(A,B)
		return E,B
	E,B=H(_D)
	if _alfa_parcial(A):
		I,J=G.size;K,L=H(True)
		if _error_suave(A,L[K],I,J)<_error_suave(A,B[E],I,J):E,B=K,L
	B=np.clip(np.rint(B),0,255).astype(np.int32)
	if difuso:w,N=G.size;E=elegir_difuso(A,B.astype(np.float32),E,w,N)
	return E,B
def encode(img_rgba,n_colors,bpp,psp_alpha=PSP_ALPHA,solo_visibles=_D):
	G=img_rgba;B=n_colors;w,D=G.size;E,F=8,32 if bpp==4 else 16;K=not(w%F or D%E);C,H=quantize(G,B,solo_visibles=solo_visibles);I=bytearray(B*4)
	for i in range(min(B,len(H))):
		r,g,b,a=(int(v)for v in H[i])
		if psp_alpha:a=min(128,(a*128+127)//255)
		I[i*4:i*4+4]=bytes((r,g,b,a))
	C=C.reshape(D,w)
	if K:L=C.reshape(D//E,E,w//F,F);A=L.transpose(0,2,1,3).reshape(-1)
	else:A=C.reshape(-1)
	if bpp==4:A=A&15;J=(A[0::2]|A[1::2]<<4).astype(_C)
	else:J=(A%max(1,B)).astype(_C)
	return bytes(J.tobytes()),bytes(I)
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
	A,B=raw_buffers(map_data,tex);bpp=4 if tex.n_colors<=16 else 8
	try:from..tools.tex_viewer import _render as C;return C(A,B,tex.width,tex.height,PSP_ALPHA,bpp),_A
	except Exception as exc:return _A,str(exc)
def decode_4bpp(map_data,tex):
	if not tex.n_colors:return _A,_E
	A,B=raw_buffers(map_data,tex)
	try:from..tools.tex_viewer import _render as C;return C(A,B[:64],tex.width,tex.height,PSP_ALPHA,4),_A
	except Exception as exc:return _A,str(exc)
def replace(map_data,tex,img):
	A=img
	if A.size!=(tex.width,tex.height):raise ValueError(_tr('la imagen debe ser de {0}x{1}, no {2}x{3}').format(tex.width,tex.height,A.size[0],A.size[1]))
	if tex.n_colors not in(16,256):raise ValueError(_tr('paleta no soportada ({0} colores)').format(tex.n_colors))
	bpp=4 if tex.n_colors<=16 else 8;B,C=encode(A.convert('RGBA'),tex.n_colors,bpp,PSP_ALPHA)
	if len(B)!=tex.pix_size:raise ValueError(_tr('los pixeles ocupan {0} y deben ocupar {1}').format(len(B),tex.pix_size))
	if len(C)!=tex.clut_size:raise ValueError(_tr('la paleta ocupa {0} y debe ocupar {1}').format(len(C),tex.clut_size))
	out=bytearray(map_data);out[tex.pix_off:tex.pix_off+len(B)]=B;out[tex.clut_off:tex.clut_off+len(C)]=C;return bytes(out)
