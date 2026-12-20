import json,re
L=[1,2,3,4,5];A=[1,2,3,4,5,6,7];I={}
def s(id,t,title,days,note='',goals=[],week=False):I['r-'+id]=dict(kind='step',time=t,title=title,days=days,note=note,goals=goals,week=week)
s('arriba','08:00','Levantarme, ducha y vestirme',L,'Como si saliera a trabajar')
s('tres','08:50','Elegir mis 3 cosas del día',L)
s('cerrar','17:00','Cerrar el portátil y salir a que me dé el aire',L,'Aunque sean 15 minutos')
s('entreno','19:10','Crossfit',[1,3],'',['m-deporte'],True)
s('correr','18:30','Salir a correr',[4],'',['m-deporte','reto-enero'],True)
s('calma','23:15','Rato tranquilo: leer o meditar',A,'Lo que te apetezca esa noche')
s('dormir','00:00','A dormir',[1,2,3,4,7])
s('casa','11:00','Orden de casa y compra',[6],'',[],True)
s('semana','19:00','Preparar la semana',[7],'Fotos del álbum, comidas y repaso',[],True)
def g(id,**k):I[id]=dict(kind='goal',**{'why':'','target':None,'steps':[],'active':True,'reto':False,'from':'2027-01-01','to':'2027-03-31',**k})
st=lambda *l:[dict(t=t,d=False) for t in l]
g('m-deporte',title='Moverme 3 días por semana',target=36,order=1,why='Crossfit, running o pádel: todo suma.')
g('m-nuevo',title='Probar algo nuevo cada mes',order=2,why='Lo que te enganche te dirá hacia dónde tirar.',steps=st('Enero: elegir algo y probarlo','Febrero: elegir algo y probarlo','Marzo: elegir algo y probarlo'))
for i,(t,w) in enumerate([('IA aplicada: curso y proyecto','Ser el desarrollador que construye con IA.'),('Bases de inversión','Entender antes de mover.'),('Leer 5 libros este año','Sin prisa, 10 minutos por la noche.'),('Reforma por fases','Una habitación cada trimestre.'),('Algo solo para mí cada mes','Peluquería, masaje o un plan a solas.')]):
  g('m-'+str(i),title=t,active=False,order=10+i,why=w,**{'from':'2027-01-01','to':'2027-12-31'})
g('reto-enero',title='Reto de enero: correr 6 días',target=6,reto=True,to='2027-01-31',why='Fallar un día no resta nada.',order=1)
for i,(t,n) in enumerate([('Hábitos atómicos',None),('Mindset',None),('Trabajo profundo',None),('Un paseo aleatorio por Wall Street',None),('El pequeño libro para invertir con sentido común',None),('AI Engineering',None)]):
  I['b-'+str(i)]=dict(kind='book',title=t,total=n,page=0,fin=False,queue=i>0,at=f'2026-12-20T10:0{9-i}:00Z')
I['cfg']=dict(kind='cfg',seedV=2,water=8,sleep=7.5,am='08:50',pm='22:45',notif=True)
seed=dict(items=I,days={});j=json.dumps(seed,ensure_ascii=False).replace('<','\\u003c')
p='www/index.html';h=open(p).read()
h=re.sub(r'(<script type="application/json" id="seed">).*?(</script>)',lambda m:m.group(1)+j+m.group(2),h,count=1,flags=re.S)
open(p,'w').write(h);print(len(I))
