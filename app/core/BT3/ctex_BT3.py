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
	def entrada(self):return{'tex_data_ptr':self.pix_blk>>2,'pal_data_ptr':self.clut_blk>>2,'tex_data_length':self.pix_size,'pal_data_length':self.clut_size,'gstex0':self.gstex0}
def header(data,base):n,A,B,C=struct.unpack_from('<4i',data,base);return n,A<<2,B,C
def parse(data,base):
	if base<0 or base+HEAD>len(data):return[]
	n,A,O,P=header(data,base)
	if not 1<=n<=65535 or A+ENTRY*n>len(data):return[]
	out=[]
	for i in range(n):e=A+ENTRY*i;B,C,D,E,F,G=struct.unpack_from('<6I',data,e);H,I=struct.unpack_from(_A,data,e+24);J,K=struct.unpack_from(_A,data,e+32);L,M=struct.unpack_from(_A,data,e+40);N=struct.unpack_from(_D,data,e+49)[0];out.append(Texture(i,e,B<<2,C<<2,D,E,F,G,J,K,N,[H,I,L,M]))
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
def entrada(w,h,n_colores,pix_size,clut_size,acc_pix,acc_clut):B=clut_size;A=pix_size;e=bytearray(ENTRY);struct.pack_into(_A,e,8,A,B);struct.pack_into(_A,e,16,A>>8,bloques_clut(B));struct.pack_into(_D,e,24,w>>7);struct.pack_into(_A,e,32,acc_pix,acc_clut);struct.pack_into(_D,e,49,gs_word(w,h,psm_de(n_colores)));e[53],e[54],e[55]=0,0,32;return bytes(e)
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
		from...tools.BT3 import dbt_viewer_BT3 as B;A,err=B._dbt_to_pil(data,tex.entrada())
		if A is not _B and sangrar:A=_sangrar(A)
		return A,err
	except Exception as exc:return _B,str(exc)
def _sangrar(img,pasadas=2):
	import numpy as np;from PIL import Image;a=np.asarray(img.convert(_C),dtype=np.int16).copy();A=a[...,3]>0
	if A.all()or not A.any():return img
	for G in range(pasadas):
		hueco=~A
		if not hueco.any():break
		F=np.where(A[...,_B],a[...,:3],0).astype(np.int32);E=np.zeros(a.shape[:2]+(3,),dtype=np.int32);C=np.zeros(a.shape[:2],dtype=np.int32)
		for D in(-1,0,1):
			for dx in(-1,0,1):
				if dx==0 and D==0:continue
				E+=np.roll(np.roll(F,D,0),dx,1);C+=np.roll(np.roll(A.astype(np.int32),D,0),dx,1)
		B=hueco&(C>0)
		if not B.any():break
		a[...,:3][B]=E[B]//C[B][:,_B];A=A|B
	return Image.fromarray(a.astype('uint8'),_C)
def _alfa_ps2(a):return 0 if a<=0 else max(1,min(128,int(round((a+1)/2))))
def encode(tex,img):
	from PIL import Image;from..import textures as H;from...tools.BT3 import dbt_viewer_BT3 as A;w,B=tex.width,tex.height;D=img.convert(_C).transpose(Image.FLIP_TOP_BOTTOM)
	if tex.psm==PSMCT32:E=D.tobytes('raw',_C);out=bytearray(E);out[3::4]=bytes(_alfa_ps2(v)for v in E[3::4]);return bytes(out),b''
	n=tex.n_colors;I,F=H.quantize(D,n);C=bytearray(n*4)
	for i in range(min(n,len(F))):r,g,b,a=(int(v)for v in F[i]);C[i*4:i*4+4]=bytes((r,g,b,_alfa_ps2(a)))
	G=bytes(bytearray(int(v)%max(1,n)for v in I))
	if tex.psm==PSMT8:return A._transform_to_bmp_order_inv(G,w,B),A._reorder_pal_data_inv(bytes(C))
	s=A._transform_to_bmp_order_inv(G,w,B);crudo=A._reorder_pixel_data_inv(A._interlacing_inv(A._tex_to_0x_inv(s)),w,B)
	if crudo is _B:raise ValueError(_tr('la medida {0}x{1} no se puede reimportar').format(w,B))
	return crudo,bytes(C)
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
	for t in texturas:A,B=raw_buffers(data,t);C,D=bloques_de(t.width,t.height,t.n_colors,A,B);out.append({'w':t.width,'h':t.height,_E:t.n_colors,_F:C,_G:D})
	return out
BASE_EFECTO=6720,10000
def banco(texturas,acumular=True,base=(0,0)):
	F=texturas;n=len(F);C=HEAD+ENTRY*n;G=bytearray();H=bytearray();D=E=0
	for t in F:A,B=t[_F],t[_G];e=bytearray(entrada(t['w'],t['h'],t[_E],len(A),len(B),D if acumular else 0,E if acumular else 0));struct.pack_into(_A,e,0,C>>2,C+len(A)>>2 if B else 0);G+=e;H+=A+B;C+=len(A)+len(B);D+=len(A)>>8;E+=bloques_clut(len(B))
	out=bytearray(HEAD);struct.pack_into('<4i',out,0,n,8,base[0]+D,base[1]+E);return bytes(out+G+H+bytes(BLK_TAIL))
def nueva(w,h,n_colores,img=_B):
	B=img;A=n_colores;from PIL import Image
	if B is _B:B=Image.new(_C,(w,h),(128,128,128,255))
	C=psm_de(A);bpp=BPP[C];D=Texture(0,0,0,0,BLK_HEAD+w*h*bpp//8+BLK_TAIL,BLK_HEAD+A*4+BLK_TAIL if A else 0,0,0,0,0,gs_word(w,h,C));E,F=encode(D,B.convert(_C).resize((w,h)));G,H=bloques_de(w,h,A,E,F);return{'w':w,'h':h,_E:A,_F:G,_G:H}
def integrity(data,base,texturas):D='discrepancia';B='ok';A=texturas;n,E,F,G=header(data,base);out=[];out.append(('texturas declaradas vs leidas',f"{n} vs {len(A)}",B if n==len(A)else D));out.append(('tabla de entradas',f"{E:X} vs {base+HEAD:X}",B if E==base+HEAD else'fuera del sitio habitual'));H=sum(t.pix_size>>8 for t in A);I=sum(1 if t.clut_size==192 else 4 for t in A);out.append(('bloques de pixeles',f"{H} vs {F}",B if H==F else D));out.append(('bloques de CLUT',f"{I} vs {G}",B if I==G else D));C=[t.index for t in A if check(t,len(data))];out.append(('texturas con avisos',str(len(C)),B if not C else str(C[:6])));return out
