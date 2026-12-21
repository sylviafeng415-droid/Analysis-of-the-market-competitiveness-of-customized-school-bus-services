import matplotlib.pyplot as p,numpy as np,csv
from itertools import product
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
p.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':11,'pdf.fonttype':42})
cs=[.6416,.3571]; names=['燃油车','纯电车']; colors=['#106395','#b2461b','#007766']
def model(d,x,a,b,c,V=54,w=3,h=.9,v=20,r=18):
 t=60*d/v; u=V/60; P=a*t; B=x/30+w; E=c*b*d; S=x/60+w+60*d/r+h
 G=u*P+E; H=u*B+5
 assert np.isclose(G-H,u*(P-B)-(5-E))
 return [t,S,S-t,P,B,P-B,b*d,E,5-E,u*P,u*B,G,H,G-H]
def data(n,rows):
 with open(n+'.csv','w',newline='',encoding='utf-8-sig') as f:
  z=csv.writer(f);z.writerow('家校km 步行m 时间系数 里程系数 元每公里 时间价值每小时 候车min 途中停站min 汽车时速 公交时速 学生汽车min 学生公交min 学生多用min 家长驾车min 家长送站min 家长节省min 折算km 能源元 多付现金元 驾车时间成本元 公交时间成本元 驾车广义元 公交广义元 公交节省元'.split())
  for q in rows:z.writerow([round(i,7) for i in [*q,*model(*q)]])
data('距离组合',((d,x,l,l,c,54,3,.9,20,18) for d,x,l,c in product(np.arange(1,6.01,.25),range(0,401,5),[1,1.25,1.5,1.75,2],cs)))
data('独立折算',product([3],[150,225,300],np.linspace(1,2,41),np.linspace(1,2,41),cs,[54],[3],[.9],[20],[18]))
data('运行组合',((3,x,1.5,1.5,c,V,w,h,v,.9*v) for x,c,V,w,h,v in product(range(0,401,25),cs,[20,40,54,60,80,100],[1,3,5,10],[0,.9,3,5,10],[10,15,20,25,30])))
def save(i):
 for ext in ['pdf','png']:p.savefig('图3-'+str(i)+'.'+ext,dpi=300,bbox_inches='tight')
 p.close()
def pair():
 return p.subplots(1,2,figsize=(9,3.45),layout='constrained')
f,axs=pair()
d=np.linspace(1,6)
for i,ax in enumerate(axs):
 ax.plot(d,(4.5 if i else 3)*d,color='#24293a',lw=2.4,label='私家车')
 for x,col,ls in zip([100,225,350],colors,['--','-.',':']):
  ax.plot(d,(x/30+3+0*d if i else x/60+3.9+60*d/18),color=col,ls=ls,lw=2,label='外站 %d m'%x)
 ax.set(xlabel='家校距离 / km',ylabel=['学生全程时间 / min','家长折算时间 / min'][i],xlim=(1,6),ylim=(0,32))
 ax.grid(alpha=.2)
 ax.legend(frameon=False,ncol=2,fontsize=9,loc='upper left')
save(1)
f,ax=p.subplots(figsize=(8,3.5),layout='constrained')
for j,c in enumerate(cs):
 ax.plot(d,1.5*d*c,color=colors[j],lw=2,ls=['-','--'][j],label=names[j]+'能源费')
 ax.plot(d,1.5*d*(2.7+c),color=colors[j],lw=2,ls=['-','--'][j],label=names[j]+'广义费用',marker=['o','s'][j],markevery=6)
for h,ls,lab in [(5,':','公交票价'),(14.45,'-.','公交广义费用')]:ax.axhline(h,color=colors[2],ls=ls,lw=2,label=lab)
ax.set(xlabel='家校距离 / km',ylabel='每次送学费用 / 元',xlim=(1,6),ylim=(0,32))
ax.legend(ncol=3,fontsize=9,frameon=False,loc='lower center',bbox_to_anchor=(.5,1))
ax.grid(alpha=.2);save(2)
def maps(i,X,Y,Z,xl,yl,limit):
 f,axs=pair()
 for j,ax in enumerate(axs):
  m=ax.contourf(X,Y,Z[j],levels=np.linspace(-limit,limit,81),cmap='RdBu',extend='both')
  ax.contour(X,Y,Z[j],levels=[0],colors='#152435',linewidths=2)
  ax.set(title=names[j],xlabel=xl,ylabel=yl)
  if i==3:
   ax.plot([1,2],[1,2],'--',color='#475361');ax.scatter(1.5,1.5,color='white',edgecolor='black',zorder=4)
  if i==5:
   ax.plot((Y[:,0]/30+3)/4.5,Y[:,0],'--',color='#28492b',lw=2)
   ax.set_xlim(1,6);ax.scatter(3,225,color='white',edgecolor='black',zorder=4)
 f.colorbar(m,ax=axs,label='公交节省的广义费用 / 元',ticks=np.linspace(-limit,limit,5))
 save(i)
B,A=np.meshgrid(np.linspace(1,2,101),np.linspace(1,2,101))
maps(3,B,A,[8.1*A+3*c*B-14.45 for c in cs],r'里程折算系数 $\lambda_d$',r'时间折算系数 $\lambda_t$',6)
D,X=np.meshgrid(np.linspace(1,6,101),np.linspace(0,400,81))
Z=[1.5*D*(2.7+c)-7.7-.03*X for c in cs]
maps(5,D,X,Z,'家校距离 / km','外站步行距离 / m',24)
V,X=np.meshgrid(np.linspace(20,100,81),np.linspace(0,400,81))
maps(6,V,X,[V/60*(10.5-X/30)+4.5*c-5 for c in cs],'家长时间价值 /（元/小时）','外站步行距离 / m',14)
f=p.figure(figsize=(9,4.1))
L,D=np.meshgrid(np.linspace(1,2,51),np.linspace(1,6,51))
for j,c in enumerate(cs):
 ax=f.add_subplot(1,2,j+1,projection='3d')
 z=L*D*(2.7+c)-14.45
 ax.plot_surface(D,L,z,cmap='RdBu',vmin=-20,vmax=20,alpha=.93)
 ax.contour(D,L,z,levels=[0],colors='black',linewidths=2)
 ax.contour(D,L,z,levels=[0],zdir='z',offset=-15,colors='black',linewidths=2)
 ax.set(xlabel='家校距离 / km',ylabel='折算系数 λ',zlabel='公交节省额 / 元',zlim=(-15,27),title=names[j])
 ax.view_init(26,-60);ax.tick_params(labelsize=9,pad=1)
f.subplots_adjust(left=0,right=.95,wspace=.18)
save(4)
