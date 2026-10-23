_G='clut'
_F='pix'
_E='colores'
_D='<I'
_C='RGBA'
_B=None
_A='<2I'
import struct
from dataclasses import dataclass,field
from..idioma import t as _tr
HEAD=32
ENTRY=64
BLK_HEAD=96
BLK_TAIL=32
GIF_TAG=bytes.fromhex('03800000000000100e00000000000000')
COLA=bytes.fromhex('01800000000000100e0000000000000000000000000000003f00000000000000')
REG_TRXPOS=81
REG_TRXREG=82
REG_TRXDIR=83
PSMCT32=0
PSMT8=19
PSMT4=20
BPP={PSMCT32:32,PSMT8:8,PSMT4:4}
NOMBRES_PSM={PSMCT32:'32 bits',PSMT8:'256 colores',PSMT4:'16 colores'}
@dataclass
class Texture:
	index:int;entry_off:int;pix_blk:int;clut_blk:int;pix_size:int;clut_size:int;blk_pix:int;blk_clut:int;acc_pix:int;acc_clut:int;gs_word:int;words:list=field(default_factory=list)
	@property
	def pix_off(self):return self.pix_blk+BLK_HEAD
	@property
	def clut_off(self):return self.clut_blk+BLK_HEAD
	@property
	def pix_bytes(self):return max(0,self.pix_size-BLK_HEAD-BLK_TAIL)
	@property
	def clut_bytes(self):return max(0,self.clut_size-BLK_HEAD-BLK_TAIL)
	@property
	def n_colors(self):return self.clut_bytes//4
	@property
	def psm(self):return self.gs_word>>12&63
	@property
	def bpp(self):return BPP.get(self.psm,0)
	@property
	def width(self):return 1<<(self.gs_word>>18&15)
	@property
	def height(self):return 1<<(self.gs_word>>22&15)
	@property
	def gstex0(self):return self.gs_word<<8
	def entrada(A):return{'tex_data_ptr':A.pix_blk>>2,'pal_data_ptr':A.clut_blk>>2,'tex_data_length':A.pix_size,'pal_data_length':A.clut_size,'gstex0':A.gstex0}
def header(data,base):A,B,C,D=struct.unpack_from('<4i',data,base);return A,B<<2,C,D
def parse(data,base):
	if base<0 or base+HEAD>len(data):return[]
	B,C,R,S=header(data,base)
	if not 1<=B<=65535 or C+ENTRY*B>len(data):return[]
	out=[]
	for D in range(B):A=C+ENTRY*D;E,F,G,H,I,J=struct.unpack_from('<6I',data,A);K,L=struct.unpack_from(_A,data,A+24);M,N=struct.unpack_from(_A,data,A+32);O,P=struct.unpack_from(_A,data,A+40);Q=struct.unpack_from(_D,data,A+49)[0];out.append(Texture(D,A,E<<2,F<<2,G,H,I,J,M,N,Q,[K,L,O,P]))
	return out
def psm_de(n_colores):
	A=n_colores
	if A==16:return PSMT4
	if A==256:return PSMT8
	return PSMCT32
def gs_word(w,h,psm):return h.bit_length()-1<<22|w.bit_length()-1<<18|psm<<12|w>>7<<7
def _trxreg(w,h,psm,n_colores):
	if n_colores in(16,256)and w==0:return 0,0
	if psm==PSMT4:return w>>1,h>>2
	if psm==PSMT8:return w>>1,h>>1
	return w,h
def _clut_trxreg(n_colores):return(8,2)if n_colores==16 else(16,16)
def bloque(datos,w2,h2):B=datos;A='<Q';C=len(B)>>4;out=bytearray(BLK_HEAD);struct.pack_into(_D,out,12,1342177280|C+7);out[16:32]=GIF_TAG;struct.pack_into(A,out,40,REG_TRXPOS);struct.pack_into(_A,out,48,w2,h2);struct.pack_into(A,out,56,REG_TRXREG);struct.pack_into(A,out,72,REG_TRXDIR);struct.pack_into(_D,out,80,32768|C);out[87]=8;return bytes(out)+bytes(B)+COLA
def bloques_de(w,h,n_colores,pix,clut):A=n_colores;B=psm_de(A);C=bloque(pix,*_trxreg(w,h,B,A));D=bloque(clut,*_clut_trxreg(A))if A else b'';return C,D
def entrada(w,h,n_colores,pix_size,clut_size,acc_pix,acc_clut):C=clut_size;B=pix_size;A=bytearray(ENTRY);struct.pack_into(_A,A,8,B,C);struct.pack_into(_A,A,16,B>>8,bloques_clut(C));struct.pack_into(_D,A,24,w>>7);struct.pack_into(_A,A,32,acc_pix,acc_clut);struct.pack_into(_D,A,49,gs_word(w,h,psm_de(n_colores)));A[53],A[54],A[55]=0,0,32;return bytes(A)
def bloques_clut(clut_size):
	A=clut_size
	if A<=0:return 0
	return 1 if A==BLK_HEAD+64+BLK_TAIL else 4
def raw_buffers(data,tex):A=data[tex.pix_off:tex.pix_off+tex.pix_bytes];B=data[tex.clut_off:tex.clut_off+tex.clut_bytes]if tex.clut_size else b'';return A,B
def expected_pix_size(tex):
	if not tex.bpp:return
	return tex.width*tex.height*tex.bpp//8
def check(tex,map_len):
	C=map_len;A=[];B=expected_pix_size(tex)
	if B is not _B and B!=tex.pix_bytes:A.append(f"tamano de pixeles {tex.pix_bytes} != {B}")
	if tex.pix_off+tex.pix_bytes>C:A.append('pixeles fuera del archivo')
	if tex.clut_size and tex.clut_off+tex.clut_bytes>C:A.append('CLUT fuera del archivo')
	if tex.psm not in BPP:A.append(f"formato de pixel no soportado ({tex.psm})")
	elif tex.psm!=PSMCT32 and tex.n_colors not in(16,256):A.append(f"nColores inesperado ({tex.n_colors})")
	return A
def decode(data,tex,sangrar=True):
	try:
		from...tools.BT3 import dbt_viewer_BT3 as B;A,C=B._dbt_to_pil(data,tex.entrada())
		if A is not _B and sangrar:A=_sangrar(A)
		return A,C
	except Exception as D:return _B,str(D)
def _sangrar(img,pasadas=2):
	import numpy as A;from PIL import Image;C=A.asarray(img.convert(_C),dtype=A.int16).copy();B=C[...,3]>0
	if B.all()or not B.any():return img
	for J in range(pasadas):
		hueco=~B
		if not hueco.any():break
		I=A.where(B[...,_B],C[...,:3],0).astype(A.int32);H=A.zeros(C.shape[:2]+(3,),dtype=A.int32);E=A.zeros(C.shape[:2],dtype=A.int32)
		for F in(-1,0,1):
			for G in(-1,0,1):
				if G==0 and F==0:continue
				H+=A.roll(A.roll(I,F,0),G,1);E+=A.roll(A.roll(B.astype(A.int32),F,0),G,1)
		D=hueco&(E>0)
		if not D.any():break
		C[...,:3][D]=H[D]//E[D][:,_B];B=B|D
	return Image.fromarray(C.astype('uint8'),_C)
def _alfa_ps2(a):return 0 if a<=0 else max(1,min(128,int(round((a+1)/2))))
def encode(tex,img):
	from PIL import Image;from..import textures as K;from...tools.BT3 import dbt_viewer_BT3 as A;B,C=tex.width,tex.height;G=img.convert(_C).transpose(Image.FLIP_TOP_BOTTOM)
	if tex.psm==PSMCT32:H=G.tobytes('raw',_C);out=bytearray(H);out[3::4]=bytes(_alfa_ps2(A)for A in H[3::4]);return bytes(out),b''
	D=tex.n_colors;L,I=K.quantize(G,D);E=bytearray(D*4)
	for F in range(min(D,len(I))):M,N,O,P=(int(A)for A in I[F]);E[F*4:F*4+4]=bytes((M,N,O,_alfa_ps2(P)))
	J=bytes(bytearray(int(A)%max(1,D)for A in L))
	if tex.psm==PSMT8:return A._transform_to_bmp_order_inv(J,B,C),A._reorder_pal_data_inv(bytes(E))
	Q=A._transform_to_bmp_order_inv(J,B,C);crudo=A._reorder_pixel_data_inv(A._interlacing_inv(A._tex_to_0x_inv(Q)),B,C)
	if crudo is _B:raise ValueError(_tr('la medida {0}x{1} no se puede reimportar').format(B,C))
	return crudo,bytes(E)
def replace(data,tex,img):
	A=img
	if A.size!=(tex.width,tex.height):raise ValueError(_tr('la imagen debe ser de {0}x{1}, no {2}x{3}').format(tex.width,tex.height,A.size[0],A.size[1]))
	if tex.psm not in BPP:raise ValueError(_tr('formato de textura no soportado'))
	C,B=encode(tex,A)
	if len(C)>tex.pix_bytes or len(B)>tex.clut_bytes:raise ValueError(_tr('la textura codificada no cabe en su hueco'))
	out=bytearray(data);out[tex.pix_off:tex.pix_off+len(C)]=C
	if B:out[tex.clut_off:tex.clut_off+len(B)]=B
	return bytes(out)
def tabla(data,texturas):
	out=[]
	for A in texturas:B,C=raw_buffers(data,A);D,E=bloques_de(A.width,A.height,A.n_colors,B,C);out.append({'w':A.width,'h':A.height,_E:A.n_colors,_F:D,_G:E})
	return out
BASE_EFECTO=6720,10000
def banco(texturas,acumular=True,base=(0,0)):
	G=texturas;H=len(G);D=HEAD+ENTRY*H;I=bytearray();J=bytearray();E=F=0
	for A in G:B,C=A[_F],A[_G];K=bytearray(entrada(A['w'],A['h'],A[_E],len(B),len(C),E if acumular else 0,F if acumular else 0));struct.pack_into(_A,K,0,D>>2,D+len(B)>>2 if C else 0);I+=K;J+=B+C;D+=len(B)+len(C);E+=len(B)>>8;F+=bloques_clut(len(C))
	out=bytearray(HEAD);struct.pack_into('<4i',out,0,H,8,base[0]+E,base[1]+F);return bytes(out+I+J+bytes(BLK_TAIL))
def nueva(w,h,n_colores,img=_B):
	B=img;A=n_colores;from PIL import Image
	if B is _B:B=Image.new(_C,(w,h),(128,128,128,255))
	C=psm_de(A);D=BPP[C];E=Texture(0,0,0,0,BLK_HEAD+w*h*D//8+BLK_TAIL,BLK_HEAD+A*4+BLK_TAIL if A else 0,0,0,0,0,gs_word(w,h,C));F,G=encode(E,B.convert(_C).resize((w,h)));H,I=bloques_de(w,h,A,F,G);return{'w':w,'h':h,_E:A,_F:H,_G:I}
def integrity(data,base,texturas):D='discrepancia';B='ok';A=texturas;E,F,G,H=header(data,base);out=[];out.append(('texturas declaradas vs leidas',f"{E} vs {len(A)}",B if E==len(A)else D));out.append(('tabla de entradas',f"{F:X} vs {base+HEAD:X}",B if F==base+HEAD else'fuera del sitio habitual'));I=sum(A.pix_size>>8 for A in A);J=sum(1 if A.clut_size==192 else 4 for A in A);out.append(('bloques de pixeles',f"{I} vs {G}",B if I==G else D));out.append(('bloques de CLUT',f"{J} vs {H}",B if J==H else D));C=[A.index for A in A if check(A,len(data))];out.append(('texturas con avisos',str(len(C)),B if not C else str(C[:6])));return out
