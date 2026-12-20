_P='PNG (*.png)'
_O='Importar PNG'
_N='image_table_ptr'
_M='image_count'
_L='pal_data_length'
_K='pal_data_ptr'
_J='psm'
_I='tex_data_ptr'
_H='gstex0'
_G='tex_data_length'
_F='index'
_E='RGBA'
_D=True
_C=False
_B='img'
_A=None
import struct
import numpy as np
from PIL import Image

_SIG=bytes([81,0,0,0,0,0,0,0])
_DBT_ENTRY_FMT='<iiiiiiiiiiiBBBBQii'
_DBT_ENTRY_SIZE=64

def _psm(gstex0):return gstex0>>20&63
def _tex0_wh(gstex0):A=gstex0;return 1<<(A>>26&15),1<<(A>>30&15)
def _ps2_alpha(a):return min(255,a*2-1)if a>0 else 0
def _alpha_to_ps2(a):return 0 if a<=0 else max(1,round((a+1)/2))
def _is_dbt(data):
	pos=data.find(_SIG)
	while pos!=-1:
		if pos+33<len(data)and data[pos+16]==82 and data[pos+32]==83:return _D
		pos=data.find(_SIG,pos+1)
	return _C
def _dbt_header(data):v=struct.unpack_from('<ii',data,0);return{_M:v[0],_N:v[1]}
def _dbt_entry(data,offset):v=struct.unpack_from(_DBT_ENTRY_FMT,data,offset);return{_I:v[0],_K:v[1],_G:v[2],_L:v[3],_H:v[15]}
def _raw_offset(ptr):return ptr*4+96
def _dbt_extract_raw(data,ptr,length):s=_raw_offset(ptr);return bytearray(data[s:s+length-128])
def _rarr(src,dst,o,n,loops):
	for A in range(loops):dst[n]=src[o];n+=1;o+=4
	return dst
def _tbr8(s,d,o,n):d=_rarr(s,d,o,n,8);d=_rarr(s,d,o+2,n+8,8);return d
def _tbr4(s,d,o,n):d=_rarr(s,d,o,n,4);o-=16;d=_rarr(s,d,o,n+4,4);o+=18;d=_rarr(s,d,o,n+8,4);o-=16;d=_rarr(s,d,o,n+12,4);return d
def _transform_to_bmp_order(px,w,h):
	C=px;out=bytearray(len(C));red=w*2;A=0;n=len(out)-w
	for B in range(w*h//(w*4*2)):
		for B in range(2):
			for B in range(w//16):out=_tbr8(C,out,A,n);n+=16;A+=32
			n-=red
		A-=red*2-17
		for B in range(2):
			for B in range(w//16):out=_tbr4(C,out,A,n);n+=16;A+=32
			n-=red
		A-=1
		for B in range(w//16):out=_tbr4(C,out,A,n);n+=16;A+=32
		n-=red
		for B in range(w//16):out=_tbr4(C,out,A,n);n+=16;A+=32
		A-=red*2+15;n-=red
		for B in range(2):
			for B in range(w//16):out=_tbr8(C,out,A,n);n+=16;A+=32
			n-=red
		A-=1
	return bytes(out)
def _interlacing(px):
	b=bytearray(len(px));n=A=0
	for B in range(len(px)//32):
		for B in range(2):
			C=0
			for B in range(8):
				for k in range(2):b[n]=px[A+C+k];n+=1
				C+=4
			A+=2
		A+=28
	return bytes(b)
def _tex_to_0x(px):
	B=bytes(px).hex().upper();C=list(B);A=[]
	for i in range(len(B)):
		if i%2==0:A.append('0'+C[i+1])
		else:A.append('0'+C[i-1])
	return bytes.fromhex(''.join(A))
def _reorder_pixel_data(px,width,height):
	out=bytearray(len(px));E=A=B=C=0;D=32
	if width>128:F=width//128;G=4
	else:F=1;G=width//32
	for H in range(height//16):
		for I in range(8):
			J=C
			for I in range(F):
				for I in range(G):out[E:E+D]=px[A:A+D];A+=width*16;E+=D
				J+=256;A=J
			C+=width*2;A=C
		B+=D;C=B;A=B
		if(H+1)%8==0:B=128*width*((H+1)//8)//2;C=B;A=B
	return bytes(out)
def _reorder_pal_data(pl):
	B=pl;out=bytearray(len(B));A=op=0;out[op:op+32]=B[A:A+32];A+=32;op=64
	for C in range(7):out[op:op+32]=B[A:A+32];A+=32;op-=32;out[op:op+32]=B[A:A+32];A+=32;op+=64;out[op:op+64]=B[A:A+64];A+=64;op+=96
	out[op:op+32]=B[A:A+32];A+=32;op-=32;out[op:op+32]=B[A:A+32];A+=32;op+=32;out[A:A+32]=B[A:A+32];return bytes(out)
_perm_cache={}
def _invert_perm(perm):
	A=[0]*len(perm)
	for(B,C)in enumerate(perm):A[C]=B
	return A
def _transform_to_bmp_order_inv(px,w,h):
	key='tbo',w,h
	if key not in _perm_cache:A=list(range(len(px)));B=_transform_to_bmp_order_generic(A,w,h);_perm_cache[key]=_invert_perm(B)
	C=_perm_cache[key];out=bytearray(len(px))
	for(D,E)in enumerate(C):out[D]=px[E]
	return bytes(out)
def _rarr_g(src,dst,o,n,loops):
	for A in range(loops):dst[n]=src[o];n+=1;o+=4
	return dst
def _tbr8_g(s,d,o,n):d=_rarr_g(s,d,o,n,8);d=_rarr_g(s,d,o+2,n+8,8);return d
def _tbr4_g(s,d,o,n):d=_rarr_g(s,d,o,n,4);o-=16;d=_rarr_g(s,d,o,n+4,4);o+=18;d=_rarr_g(s,d,o,n+8,4);o-=16;d=_rarr_g(s,d,o,n+12,4);return d
def _transform_to_bmp_order_generic(px,w,h):
	C=px;out=[_A]*len(C);red=w*2;A=0;n=len(out)-w
	for B in range(w*h//(w*4*2)):
		for B in range(2):
			for B in range(w//16):out=_tbr8_g(C,out,A,n);n+=16;A+=32
			n-=red
		A-=red*2-17
		for B in range(2):
			for B in range(w//16):out=_tbr4_g(C,out,A,n);n+=16;A+=32
			n-=red
		A-=1
		for B in range(w//16):out=_tbr4_g(C,out,A,n);n+=16;A+=32
		n-=red
		for B in range(w//16):out=_tbr4_g(C,out,A,n);n+=16;A+=32
		A-=red*2+15;n-=red
		for B in range(2):
			for B in range(w//16):out=_tbr8_g(C,out,A,n);n+=16;A+=32
			n-=red
		A-=1
	return out
def _interlacing_inv(px):
	key='il',len(px)
	if key not in _perm_cache:A=list(range(len(px)));B=_interlacing_generic(A);_perm_cache[key]=_invert_perm(B)
	C=_perm_cache[key];out=bytearray(len(px))
	for(D,E)in enumerate(C):out[D]=px[E]
	return bytes(out)
def _interlacing_generic(px):
	n=len(px);b=[_A]*n;A=0;B=0
	for C in range(n//32):
		for C in range(2):
			D=0
			for C in range(8):
				for k in range(2):b[B]=px[A+D+k];B+=1
				D+=4
			A+=2
		A+=28
	return b
def _reorder_pixel_data_inv(px,width,height):
	key='rpd',width,height
	if key not in _perm_cache:
		B=list(range(len(px)));A=_reorder_pixel_data_generic(B,width,height)
		if _A in A or sorted(A)!=list(range(len(px))):return
		_perm_cache[key]=_invert_perm(A)
	C=_perm_cache[key];out=bytearray(len(px))
	for(D,E)in enumerate(C):out[D]=px[E]
	return bytes(out)
def _reorder_pixel_data_generic(px,width,height):
	out=[_A]*len(px);E=A=B=C=0;D=32
	if width>128:F=width//128;G=4
	else:F=1;G=width//32
	for H in range(height//16):
		for I in range(8):
			J=C
			for I in range(F):
				for I in range(G):out[E:E+D]=px[A:A+D];A+=width*16;E+=D
				J+=256;A=J
			C+=width*2;A=C
		B+=D;C=B;A=B
		if(H+1)%8==0:B=128*width*((H+1)//8)//2;C=B;A=B
	return out
def _tex_to_0x_inv(px):
	out=bytearray(len(px)//2)
	for i in range(0,len(px),2):A=px[i]&15;B=px[i+1]&15;out[i//2]=B<<4|A
	return bytes(out)
def _reorder_pal_data_inv(pl):
	key='pal',len(pl)
	if key not in _perm_cache:A=list(range(len(pl)));B=_reorder_pal_data_generic(A);_perm_cache[key]=_invert_perm(B)
	C=_perm_cache[key];out=bytearray(len(pl))
	for(D,E)in enumerate(C):out[D]=pl[E]
	return bytes(out)
def _reorder_pal_data_generic(pl):
	B=pl;out=[_A]*len(B);A=op=0;out[op:op+32]=B[A:A+32];A+=32;op=64
	for C in range(7):out[op:op+32]=B[A:A+32];A+=32;op-=32;out[op:op+32]=B[A:A+32];A+=32;op+=64;out[op:op+64]=B[A:A+64];A+=64;op+=96
	out[op:op+32]=B[A:A+32];A+=32;op-=32;out[op:op+32]=B[A:A+32];A+=32;op+=32;out[A:A+32]=B[A:A+32];return out
def _indexado_a_pil(indices,pal,w,h):p=np.frombuffer(bytes(pal),dtype=np.uint8).reshape(-1,4);a=np.frombuffer(bytes(indices),dtype=np.uint8)[:w*h];return Image.fromarray(p[a].reshape(h,w,4),_E)
def _dbt_to_pil(data,entry):
	G=entry[_H]
	if not G:return _A,'sin gstex0'
	E=_psm(G);w,A=_tex0_wh(G);I=entry[_G];J=entry[_L]
	if I<=128:return _A,'tex_data_length <= 128'
	try:
		H=_dbt_extract_raw(data,entry[_I],I);B=_dbt_extract_raw(data,entry[_K],J)if J>128 else _A
		if E==19:
			indices=bytearray(_transform_to_bmp_order(bytearray(H),w,A));F=_reorder_pal_data(bytearray(B));C=[]
			for i in range(256):r,g,b,a=F[i*4],F[i*4+1],F[i*4+2],_ps2_alpha(F[i*4+3]);C.extend([r,g,b,a])
			D=_indexado_a_pil(indices,C,w,A);return D.transpose(Image.FLIP_TOP_BOTTOM),_A
		elif E==20:
			s=_tex_to_0x(_interlacing(_reorder_pixel_data(bytearray(H),w,A)));indices=bytearray(_transform_to_bmp_order(bytearray(s),w,A));C=[]
			for i in range(16):r,g,b,a=B[i*4],B[i*4+1],B[i*4+2],_ps2_alpha(B[i*4+3]);C.extend([r,g,b,a])
			D=_indexado_a_pil(indices,C,w,A);return D.transpose(Image.FLIP_TOP_BOTTOM),_A
		elif E==0:a=np.frombuffer(bytes(H),dtype=np.uint8)[:w*A*4].reshape(A,w,4).copy();K=a[...,3].astype(np.int16)*2-1;a[...,3]=np.where(a[...,3]>0,np.clip(K,0,255),0).astype(np.uint8);D=Image.fromarray(a,_E);return D.transpose(Image.FLIP_TOP_BOTTOM),_A
		else:return _A,f"psm={E} no soportado"
	except Exception as exc:return _A,str(exc)
def _quantize_rgba(img_rgba,n_colors):
	L='RGB';F=img_rgba;B=n_colors;M=F.mode==_E
	if not M:
		N=F.convert(L);C=N.quantize(colors=B,method=Image.Quantize.MEDIANCUT);A=C.getpalette()
		while len(A)<B*3:A.extend([0,0,0])
		indices=list(C.tobytes());return indices,A,[255]*B
	D=list(F.getdata());J=[a==0 for(A,A,A,a)in D];G=any(J);E=max(1,B-(1 if G else 0));K=[(int(r*a/255),int(g*a/255),int(b*a/255))for(r,g,b,a)in D if a>0]or[(0,0,0)];src=Image.new(L,(len(K),1));src.putdata(K);C=src.quantize(colors=E,method=Image.Quantize.MEDIANCUT);A=C.getpalette()
	while len(A)<E*3:A.extend([0,0,0])
	O=list(C.tobytes());P=E if G else _A;indices=[0]*len(D);it=iter(O)
	for(i,Q)in enumerate(J):indices[i]=P if Q else next(it)
	if G:
		A=A[:E*3]+[0,0,0]
		while len(A)<B*3:A.extend([0,0,0])
	H=[0]*B
	for(i,I)in enumerate(indices):
		a=D[i][3]
		if I<B and a>H[I]:H[I]=a
	return indices,A,H
def _encode_psmt8(img_rgba,w,h):
	C=img_rgba.transpose(Image.FLIP_TOP_BOTTOM);indices,B,D=_quantize_rgba(C,256);A=bytearray(1024)
	for i in range(256):A[i*4]=B[i*3];A[i*4+1]=B[i*3+1];A[i*4+2]=B[i*3+2];A[i*4+3]=_alpha_to_ps2(D[i])
	E=bytes(indices);F=_transform_to_bmp_order_inv(E,w,h);G=_reorder_pal_data_inv(bytes(A));return F,G
def _encode_psmt4(img_rgba,w,h):
	if h<32 or w<32:raise ValueError('Esta textura PSMT4 no se puede re-codificar: se necesitan al menos 32px de ancho y de alto.')
	D=img_rgba.transpose(Image.FLIP_TOP_BOTTOM);indices,B,E=_quantize_rgba(D,16);A=bytearray(64)
	for i in range(16):A[i*4]=B[i*3];A[i*4+1]=B[i*3+1];A[i*4+2]=B[i*3+2];A[i*4+3]=_alpha_to_ps2(E[i])
	F=bytes(indices);s=_transform_to_bmp_order_inv(F,w,h);G=_tex_to_0x_inv(s);H=_interlacing_inv(G);C=_reorder_pixel_data_inv(H,w,h)
	if C is _A:raise ValueError('Esta textura PSMT4 no se puede re-codificar: la permutación inversa no es válida para estas dimensiones.')
	return C,bytes(A)
def _encode_psmct32(img_rgba,w,h):
	A=img_rgba.transpose(Image.FLIP_TOP_BOTTOM).convert(_E);B=list(A.getdata());out=bytearray(w*h*4)
	for(i,(r,g,b,a))in enumerate(B):out[i*4]=r;out[i*4+1]=g;out[i*4+2]=b;out[i*4+3]=_alpha_to_ps2(a)
	return bytes(out),_A
def _inject_dbt(file_data,entry,img_rgba):
	J='Los datos codificados exceden el espacio original en el archivo.';D=img_rgba;K=entry[_H];H=_psm(K);w,E=_tex0_wh(K)
	if D.size!=(w,E):raise ValueError(f"Tamaño incorrecto: se requiere {w}×{E}px, la imagen es {D.size[0]}×{D.size[1]}px.")
	data=bytearray(file_data)
	if H==19:
		A,C=_encode_psmt8(D,w,E);B=_raw_offset(entry[_I]);F=_raw_offset(entry[_K]);G=entry[_G]-128;I=entry[_L]-128
		if len(A)>G or len(C)>I:raise ValueError(J)
		data[B:B+len(A)]=A;data[F:F+len(C)]=C
	elif H==20:
		A,C=_encode_psmt4(D,w,E);B=_raw_offset(entry[_I]);F=_raw_offset(entry[_K]);G=entry[_G]-128;I=entry[_L]-128
		if len(A)>G or len(C)>I:raise ValueError(J)
		data[B:B+len(A)]=A;data[F:F+len(C)]=C
	elif H==0:
		A,L=_encode_psmct32(D,w,E);B=_raw_offset(entry[_I]);G=entry[_G]-128
		if len(A)>G:raise ValueError(J)
		data[B:B+len(A)]=A
	else:raise ValueError(f"psm={H} no soportado para import.")
	return bytes(data)
def parse_dbt(data):
	if not _is_dbt(data):return[]
	A=_dbt_header(data);D=A[_N]*4;B=[]
	for i in range(A[_M]):
		C=D+i*_DBT_ENTRY_SIZE
		if C+_DBT_ENTRY_SIZE>len(data):break
		e=_dbt_entry(data,C)
		if not e[_H]or e[_G]<=128:continue
		w,E=_tex0_wh(e[_H]);F=_psm(e[_H]);G,err=_dbt_to_pil(data,e);B.append({_F:i,'w':w,'h':E,_J:F,'entry':e,_B:G,'error':err})
	return B
