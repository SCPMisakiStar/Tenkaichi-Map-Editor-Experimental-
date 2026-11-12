_T='Namek Destruido'
_S='Tierra en Ruinas'
_R=False
_Q='indice'
_P='dist'
_O='dir'
_N='size'
_M='bajo'
_L='on'
_K='pos'
_J='<3f'
_I='objects_offset'
_H='objects'
_G='<4f'
_F='alto'
_E='<f'
_D='offset'
_C='<2i'
_B=None
_A='<i'
import math,struct
from.idioma import t as _tr
MAGIC=1146110285
TABLE=16
SLOTS=20
LIGHT=1
AMBIENT=15
DUST=13
HAZE=14
PARTICLES=10
HEIGHT=0
def valid(data):return len(data)>=256 and struct.unpack_from('<I',data,0)[0]==MAGIC
def header(data):B,A=struct.unpack_from(_C,data,8);return{_H:B,_I:A,'slots':max(0,(A//4-6)//2)}
def entries(data):
	info=header(data);out=[]
	for i in range(info['slots']):first,B=struct.unpack_from(_C,data,TABLE+8*i);out.append({'index':i,'first':first,_D:B})
	C=sorted(e[_D]for e in out if e[_D]>0)
	for e in out:
		if e[_D]<=0:e[_N]=0;continue
		A=[A for A in C if A>e[_D]];e[_N]=(A[0]if A else len(data))-e[_D]
	return out
def objects(data):
	info=header(data);out=[]
	for i in range(info[_H]):base=info[_I]+64*i;A=struct.unpack_from('<16i',data,base);pos=struct.unpack_from(_J,data,base+32);radio=struct.unpack_from(_E,data,base+44)[0];giro=struct.unpack_from(_E,data,base+52)[0];out.append({'index':i,'ex':A[4],_D:base,_K:[pos[0],pos[1],-pos[2]],'radius':radio,'head':A[:4],'objeto':A[2],'giro':giro})
	return out
def set_objeto_giro(data,offset,giro):A=bytearray(data);struct.pack_into(_E,A,offset+52,float(giro));return bytes(A)
def _shift(d,desde,delta):
	C=desde
	for i in range(SLOTS-1):
		base=TABLE+8*i
		if base+8>len(d):break
		B,A=struct.unpack_from(_C,d,base)
		if A>=C:struct.pack_into(_C,d,base,B,A+delta)
	B,A=struct.unpack_from(_C,d,8)
	if A>=C:struct.pack_into(_C,d,8,B,A+delta)
def add_object(data,bloque,ex):info=header(data);n=info[_H];base=info[_I];fin=base+64*n;B=bytearray(bloque[:64].ljust(64,b'\x00'));struct.pack_into(_A,B,16,int(ex));A=bytearray(data[:fin])+B+bytearray(data[fin:]);_shift(A,fin,64);struct.pack_into(_C,A,8,n+1,base);return bytes(A)
def remove_object(data,index):
	info=header(data);n=info[_H]
	if not 0<=index<n:raise ValueError(_tr('disparador inexistente'))
	base=info[_I];B=base+64*index;A=bytearray(data[:B])+bytearray(data[B+64:]);_shift(A,B,-64);struct.pack_into(_C,A,8,n-1,base)
	for i in range(n-1):
		C=base+64*i;D=struct.unpack_from(_A,A,C+16)[0]
		if D>index:struct.pack_into(_A,A,C+16,D-1)
	return bytes(A)
def _slot(data,index):first,A=struct.unpack_from(_C,data,TABLE+8*index);return first,A
def light(data):
	C,A=_slot(data,LIGHT)
	if A<=0:return
	pos=struct.unpack_from(_G,data,A);B=struct.unpack_from(_G,data,A+16);return{_K:list(pos[:3]),_O:list(B[:3])}
def set_light(data,pos):
	out=bytearray(data);B,A=_slot(out,LIGHT)
	if A<=0:raise ValueError(_tr('este mapa no tiene bloque de luz'))
	x,y,z=[float(v)for v in pos];n=math.sqrt(x*x+y*y+z*z)
	if n<1e-06:raise ValueError(_tr('la posición de la luz no puede ser cero'))
	struct.pack_into(_G,out,A,x,y,z,1.);struct.pack_into(_G,out,A+16,x/n,y/n,z/n,1.);return bytes(out)
def light_angles(data):
	info=light(data)
	if info is _B:return
	x,y,z=info[_K];dist=math.sqrt(x*x+y*y+z*z)
	if dist<1e-06:return
	return{'giro':math.degrees(math.atan2(x,z)),'altura':math.degrees(math.asin(max(-1.,min(1.,y/dist)))),_P:dist}
def set_light_angles(data,giro,altura,dist=_B):actual=light_angles(data);radio=float(dist)if dist else actual[_P]if actual else 1e3;a=math.radians(float(giro));b=math.radians(float(altura));A=radio*math.cos(b);return set_light(data,(A*math.sin(a),radio*math.sin(b),A*math.cos(a)))
def sun_view_dir(data):
	info=light(data)
	if info is _B:return
	x,y,z=info[_O];return x,-z,y
def particles(data):
	G,A=_slot(data,PARTICLES)
	if A<=0:return
	B,C,D,E=struct.unpack_from(_G,data,A);F=struct.unpack_from(_A,data,A+16)[0];return{'vel':(B,C,D),_N:E,_L:bool(F),'count':data[A+22],'extra':(data[A+20],data[A+21],data[A+23])}
def set_particles(data,vel,size,on,count):
	C=vel;D,A=_slot(data,PARTICLES)
	if A<=0:return data
	B=bytearray(data);struct.pack_into(_G,B,A,float(C[0]),float(C[1]),float(C[2]),float(size));struct.pack_into(_A,B,A+16,1 if on else 0);B[A+22]=max(0,min(255,int(count)));return bytes(B)
SPLASH_BIT=2
LUNA=12
LUNA_BIT=16
def moon(data):
	B,A=_slot(data,LUNA)
	if A<=0:return
	return bool(struct.unpack_from(_A,data,A)[0]&LUNA_BIT)
def set_moon(data,on):
	D,B=_slot(data,LUNA)
	if B<=0:return data
	C=bytearray(data);A=struct.unpack_from(_A,C,B)[0];A=A|LUNA_BIT if on else A&~LUNA_BIT;struct.pack_into(_A,C,B,A);return bytes(C)
SPLASH_VETO=8
def ambient_flags(data):
	B,A=_slot(data,HEIGHT)
	if A<=0:return 0
	return struct.unpack_from(_A,data,A+4)[0]
def set_ambient_bit(data,bit,on):
	D,B=_slot(data,HEIGHT)
	if B<=0:return data
	C=bytearray(data);A=struct.unpack_from(_A,C,B+4)[0];A=A|bit if on else A&~bit;struct.pack_into(_A,C,B+4,A);return bytes(C)
SPAWNS=3
NOMBRES_SPAWN='PJ 1','PJ 2','PJ 3','PJ 4','Solo equipo 1','Solo equipo 2'
def spawns(data):
	B,A=_slot(data,SPAWNS)
	if A<=0:return[]
	out=[]
	for k in range(B):v=struct.unpack_from('<8f',data,A+32*k);out.append({_Q:k,'nombre':_tr(NOMBRES_SPAWN[k])if k<len(NOMBRES_SPAWN)else _tr('Punto {0}').format(k),_K:(v[0],v[1],-v[2]),'mira':(v[4],v[5],-v[6])})
	return out
def set_spawn(data,indice,pos,mira):
	C=indice;A=mira;E,D=_slot(data,SPAWNS)
	if D<=0 or not 0<=C<E:return data
	B=bytearray(data);base=D+32*C;struct.pack_into(_J,B,base,float(pos[0]),float(pos[1]),-float(pos[2]));struct.pack_into(_J,B,base+16,float(A[0]),float(A[1]),-float(A[2]));return bytes(B)
def height(data):
	B,A=_slot(data,HEIGHT)
	if A<=0:return
	return struct.unpack_from(_E,data,A+8)[0]
def set_height(data,valor):
	C,A=_slot(data,HEIGHT)
	if A<=0:return data
	B=bytearray(data);struct.pack_into(_E,B,A+8,float(valor));return bytes(B)
LUZ_AGUA=9
AGUA=16
LUZ_AGUA_DEFECTO=(.5727459788322449,.8192319869995117,.028660999611020088),1.,2e3
def agua_activa(data):
	B,A=_slot(data,AGUA)
	if A<=0:return _R
	return struct.unpack_from(_A,data,A)[0]!=0
def set_agua_activa(data,on):
	C,A=_slot(data,AGUA)
	if A<=0:return data
	B=bytearray(data);struct.pack_into(_A,B,A,1 if on else 0);return bytes(B)
def filtro_agua(data):
	B,A=_slot(data,AGUA)
	if A<=0:return
	return tuple(data[A+4:A+8])
def set_filtro_agua(data,rgba):
	C,A=_slot(data,AGUA)
	if A<=0:return data
	B=bytearray(data);B[A+4:A+8]=bytes(int(A)for A in rgba);return bytes(B)
def luz_agua(data):
	B,A=_slot(data,LUZ_AGUA)
	if A<=0:return
	f=struct.unpack_from('<5f',data,A);return{_O:list(f[0:3]),'fuerza':f[3],_P:f[4],_L:data[A+22]!=0,'relieve':tuple(data[A+23:A+27]),'superficie':tuple(data[A+27:A+31])}
def set_luz_agua(data,dir=_B,fuerza=_B,dist=_B,on=_B,relieve=_B,superficie=_B):
	C,A=_slot(data,LUZ_AGUA)
	if A<=0:return data
	B=bytearray(data)
	if dir is not _B:struct.pack_into(_J,B,A,*(float(v)for v in dir))
	if fuerza is not _B:struct.pack_into(_E,B,A+12,float(fuerza))
	if dist is not _B:struct.pack_into(_E,B,A+16,float(dist))
	if on is not _B:B[A+22]=1 if on else 0
	if relieve is not _B:B[A+23:A+27]=bytes(int(A)for A in relieve)
	if superficie is not _B:B[A+27:A+31]=bytes(int(A)for A in superficie)
	return bytes(B)
ESCENARIO=0
AMBIENTE_NIVEL={5:_F,16:_F,28:_M}
AMBIENTE_INDICE={_F:5,_M:28}
AMBIENTE_BT3={15:_F,4:_M}
AMBIENTE_INDICE_BT3={_F:15,_M:4}
DESTINOS_BT3=(0,'Desactivada'),(1,_S),(2,_T)
ESCENARIOS_BT3='Yermos - Día','Zona Rocosa - Día','Namek',_T,'Torneo de Artes Marciales - Día','Templo de Kamisama','Torneo de Cell - Tarde','Mundo Supremo','Habitación del Tiempo','Ciudad en Ruinas - Día','Carretera Montañosa - Día','Islas','Kame House','Planeta - Noche','Glaciar',_S,'Espacio Exterior','Aldea Pingüino','Infierno','Desierto - Día','Castillo del Rey','Torre Músculo','Monte Paoz','Yermos - Tarde','Yermos - Noche','Zona Rocosa - Tarde','Zona Rocosa - Noche','Torneo de Artes Marciales - Tarde','Torneo de Cell - Día','Ciudad en Ruinas - Tarde','Ciudad en Ruinas - Noche','Desierto - Tarde','Desierto - Noche','Carretera Montañosa - Tarde','Planeta - Tarde','Tierra - Extra','Namek - Extra','Templo de Kamisama - Extra','Referencia de Personajes - Extra'
def destruction(data):
	B,A=_slot(data,ESCENARIO)
	if A<=0:return
	return struct.unpack_from(_A,data,A+12)[0]
def set_destruction(data,valor):
	C,A=_slot(data,ESCENARIO)
	if A<=0:return data
	B=bytearray(data);struct.pack_into(_A,B,A+12,int(valor));return bytes(B)
def scenario(data):
	B,A=_slot(data,ESCENARIO)
	if A<=0:return
	return struct.unpack_from(_A,data,A)[0]
def set_scenario(data,valor):
	C,A=_slot(data,ESCENARIO)
	if A<=0:return data
	B=bytearray(data);struct.pack_into(_A,B,A,int(valor));return bytes(B)
def ambient_sound(data,bt3=_R):
	B='nivel';A=scenario(data)
	if A is _B:return
	if bt3:return{_Q:A,_L:A in AMBIENTE_BT3,B:AMBIENTE_BT3.get(A,_F)}
	return{_Q:A,_L:A in AMBIENTE_NIVEL,B:AMBIENTE_NIVEL.get(A,_F)}
def set_ambient_sound(data,on,nivel,apagado=0,bt3=_R):
	A=AMBIENTE_INDICE_BT3 if bt3 else AMBIENTE_INDICE
	if on:return set_scenario(data,A.get(nivel,next(iter(A.values()))))
	return set_scenario(data,int(apagado))
def color(data,index,word=0):
	B,A=_slot(data,index)
	if A<=0:return
	raw=struct.unpack_from('<I',data,A+4*word)[0];return tuple(raw.to_bytes(4,'little'))
def set_color(data,index,rgba,word=0):
	out=bytearray(data);B,A=_slot(out,index)
	if A<=0:raise ValueError(_tr('bloque no disponible'))
	struct.pack_into('<4B',out,A+4*word,*[max(0,min(255,int(v)))for v in rgba]);return bytes(out)
def set_head(data,offset,words):
	A=words
	if not A:return data
	B=bytearray(data)
	for(i,v)in enumerate(list(A)[:4]):struct.pack_into(_A,B,offset+4*i,int(v))
	return bytes(B)
