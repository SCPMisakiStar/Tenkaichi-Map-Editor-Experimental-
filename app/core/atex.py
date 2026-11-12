_A='<i'
import struct
from.bma7 import Texture
from.idioma import t as _tr
HEAD=32
ENTRY=96
PIX=128
def valid(data):
	if len(data)<128:return False
	count,offset=struct.unpack_from('<2i',data,0);return 0<count<64 and 0<offset<<2<len(data)
def parse(data):
	if not valid(data):return[]
	count,offset=struct.unpack_from('<2i',data,0);base=offset<<2;out=[]
	for i in range(count):
		e=base+96*i
		if e+96>len(data):break
		D,E,F,B,G,H,I,L,J,K=struct.unpack_from('<10i',data,e);a,b=1<<data[e+40],1<<data[e+41];A=struct.unpack_from(_A,data,e+24)[0]
		if A and a>>7==A and b>>7!=A:w,C=a,b
		else:w,C=b,a
		out.append(Texture(i,D<<2,E<<2,F,B,B>>2,G,H,I,J,K,w,C,data[e+42],data[e+43],struct.unpack_from(_A,data,e+44)[0]))
	return out
def blank(width,height,colors=16,marca=0,flag38=0):
	A=flag38;from.builder import pix_bytes as B;C=bytes(B(width,height,colors));D=bytes(colors*4);out=bytearray(_armar(width,height,colors,C,D,marca))
	if A:struct.pack_into(_A,out,56,int(A))
	return bytes(out)
def build(width,height,colors,img,marca=0):
	from.builder import encode_texture as C,pix_bytes as D;A,E=C(img,width,height,colors);B=D(width,height,colors)
	if len(A)!=B:raise ValueError(_tr('los pixeles ocupan {0} y deben ocupar {1}').format(len(A),B))
	return _armar(width,height,colors,A,E,marca)
def _armar(width,height,colors,pix,clut,marca):B=clut;A=pix;C=PIX+len(A);out=bytearray(C+len(B));D,E=len(A)>>6,max(1,len(B)>>8);struct.pack_into('<4i',out,0,1,HEAD>>2,D,E);e=HEAD;struct.pack_into('<6i',out,e,PIX>>2,C>>2,len(A),len(B),D,E);struct.pack_into(_A,out,e+24,width>>7);out[e+40]=max(0,height.bit_length()-1);out[e+41]=max(0,width.bit_length()-1);out[e+43]=8 if colors<=16 else 9;out[e+45]=int(marca)&255;struct.pack_into('<3i',out,e+52,-1,-1,-1);out[PIX:PIX+len(A)]=A;out[C:C+len(B)]=B;return bytes(out)
