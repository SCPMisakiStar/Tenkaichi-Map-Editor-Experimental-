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
	for E in range(count):
		A=base+96*E
		if A+96>len(data):break
		I,J,K,F,L,M,N,Q,O,P=struct.unpack_from('<10i',data,A);B,C=1<<data[A+40],1<<data[A+41];D=struct.unpack_from(_A,data,A+24)[0]
		if D and B>>7==D and C>>7!=D:G,H=B,C
		else:G,H=C,B
		out.append(Texture(E,I<<2,J<<2,K,F,F>>2,L,M,N,O,P,G,H,data[A+42],data[A+43],struct.unpack_from(_A,data,A+44)[0]))
	return out
def blank(width,height,colors=16,marca=0,flag38=0):
	B=flag38;A=height;from.builder import pix_bytes as C;D=bytes(C(width,A,colors));E=bytes(colors*4);out=bytearray(_armar(width,A,colors,D,E,marca))
	if B:struct.pack_into(_A,out,56,int(B))
	return bytes(out)
def build(width,height,colors,img,marca=0):
	A=height;from.builder import encode_texture as D,pix_bytes as E;B,F=D(img,width,A,colors);C=E(width,A,colors)
	if len(B)!=C:raise ValueError(_tr('los pixeles ocupan {0} y deben ocupar {1}').format(len(B),C))
	return _armar(width,A,colors,B,F,marca)
def _armar(width,height,colors,pix,clut,marca):C=clut;B=pix;D=PIX+len(B);out=bytearray(D+len(C));E,F=len(B)>>6,max(1,len(C)>>8);struct.pack_into('<4i',out,0,1,HEAD>>2,E,F);A=HEAD;struct.pack_into('<6i',out,A,PIX>>2,D>>2,len(B),len(C),E,F);struct.pack_into(_A,out,A+24,width>>7);out[A+40]=max(0,height.bit_length()-1);out[A+41]=max(0,width.bit_length()-1);out[A+43]=8 if colors<=16 else 9;out[A+45]=int(marca)&255;struct.pack_into('<3i',out,A+52,-1,-1,-1);out[PIX:PIX+len(B)]=B;out[D:D+len(C)]=C;return bytes(out)
