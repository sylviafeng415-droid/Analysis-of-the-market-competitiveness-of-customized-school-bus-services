from pathlib import Path
import csv,os
from itertools import product
import numpy as np
import matplotlib.pyplot as p
from matplotlib.patches import Patch
os.chdir(Path(__file__).parent)
p.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':11,'pdf.fonttype':42})
def write(n,head,rows):
 with open(n+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(head.split())
  for row in rows:w.writerow([round(float(z),7) if not isinstance(z,str) else z for z in row])
def save(i):
 for ext in ['png','pdf']:p.savefig(f'图4-{i}.'+ext,bbox_inches='tight',dpi=320)
 p.close()
def compare(x=225,t=1,dw=0,V=54,k=3,e=1,r=2):
 w=x/60-t; a=2*w-dw; b=w-dw-e
 return a,a*V/60,b-(k-1)*r,b-(k-1)*r/2,b
write('住宅接送','外站米 内站分钟 内站多等分钟 元每小时 家长省分钟 家庭省元 首站省分钟 平均省分钟 末站省分钟',((*q,*compare(*q)) for q in product(range(0,401,5),np.arange(0,3.01,.25),[-2,0,1,2,3,5,7],[20,40,54,60,80,100])))
write('线路','外站米 小区数 出区分钟 后续进出分钟 首站省分钟 平均省分钟 末站省分钟',((x,k,e,r,*compare(x,1,0,54,k,e,r)[2:]) for x,k,e,r in product(range(0,401,5),range(1,7),np.arange(.5,3.01,.5),np.arange(1,6.01,.5))))
cars=[.6416,.3571]
def costs(d,a,b,c):
 g=d*(2.7*a+c*b)
 return g,g-14.45,g-9.5,9.5*d/g,14.45*d/g
write('驾车比较','家校公里 时间系数 里程系数 单位能源费 驾车广义费用 外站较驾车省元 内站较驾车省元 内站持平公里 外站持平公里',((*q,*costs(*q)) for q in product(np.arange(1,6.01,.1),np.linspace(1,2,21),np.linspace(1,2,21),cars)))
def routes():
 for n in [(2,2,2),(4,1,1),(1,1,4)]:
  for mode in product([0,1],repeat=3):
   for j in range(3):
    h=sum(.5+.2*q for q in n[j+1:])
    base=16.75+h
    gain=1.75*mode[j]-2*sum(mode[j+1:])
    yield '-'.join(map(str,n)),''.join('内' if z else '外' for z in mode),j+1,n[j],base,base-gain,gain,5.5*mode[j],4.95*mode[j]
write('逐站','人数分布 设站顺序 站序 人数 全外站学生时间 方案学生时间 学生省分钟 家长省分钟 家庭省元',routes())
assert compare()==(5.5,4.95,-2.25,-.25,1.75)
for i in [1,4]:
 f=p.figure(figsize=(9.6,3.65));a=f.add_axes([.015,.08,.4,.86],projection='3d');b=f.add_axes([.57,.18,.4,.76])
 X,Y=np.meshgrid(np.linspace(0,400,81),np.linspace(0,3,41) if i==1 else np.linspace(20,100,41))
 Z=2*(X/60-Y) if i==1 else 2*(X/60-1)*Y/60
 yl='内站单程时间 / min' if i==1 else '时间价值 /（元/h）';xl='外站步行距离 / m';zl='家长节省时间 / min' if i==1 else '家庭节省额 / 元'
 v=14 if i==1 else 20
 a.plot_surface(X,Y,Z,cmap='RdBu',vmin=-v,vmax=v)
 a.set(xlabel=xl,ylabel=yl,zlabel=zl);a.view_init(32,-140 if i==1 else -60);a.tick_params(labelsize=8,pad=1)
 b.contourf(X,Y,Z,levels=80,cmap='RdBu',vmin=-v,vmax=v)
 lines=b.contour(X,Y,Z,levels=[-2,0,2,4,6,8,10,12,16],colors='#132b42',linewidths=.8)
 b.clabel(lines,fontsize=10,fmt='%g');b.contour(X,Y,Z,levels=[0],colors='black',linewidths=2)
 b.scatter(225,1 if i==1 else 54,s=50,facecolor='white',edgecolor='black',zorder=5)
 b.set(xlabel=xl,ylabel=yl);save(i)
f,ax=p.subplots(figsize=(8.6,3.3),layout='constrained')
for j,(lab,z,col) in enumerate(zip(['步行减少','车内增加','全程净节省'],[[2.75]*4,[5,3,1,3],[-2.25,-.25,1.75,-.25]],['#659ebd','#d99755','#03695f'])):
 bar=ax.bar(np.arange(4)+(j-1)*.24,z,width=.23,label=lab,color=col);ax.bar_label(bar,fmt='%.2f',padding=2,fontsize=10)
ax.set(xticks=range(4),xticklabels=['第一站','第二站','第三站','人均'],ylabel='时间 / min',ylim=(-3.3,6.2));ax.axhline(0,color='#243649',lw=.9);ax.legend(ncol=3,frameon=False,loc='upper right')
save(2)
f,axs=p.subplots(1,2,figsize=(9.4,3.65),layout='constrained')
R,K=np.meshgrid(range(1,7),range(1,7))
for ax,x in zip(axs,[225,300]):
 z=x/60-2-(K-1)*R/2
 ax.imshow(z,origin='lower',cmap='RdBu',vmin=-6,vmax=6,aspect='auto')
 for (y,j),val in np.ndenumerate(z):ax.text(j,y,f'{val:g}',ha='center',va='center',fontsize=10,color='white' if abs(val)>3.5 else '#14283c')
 ax.set(title=f'外站步行距离 {x} m',xlabel='后续每个小区进出时间 / min',ylabel='接送小区数',xticks=range(6),yticks=range(6),xticklabels=range(1,7),yticklabels=range(1,7))
save(3)
f,axs=p.subplots(1,2,figsize=(9,3.8));f.subplots_adjust(left=.085,right=.98,top=.89,bottom=.29,wspace=.26)
pal=['#f1c4a5','#9ed7cd','#7aa7ce']
L=np.linspace(1,2,150)
for ax,c,title in zip(axs,cars,['燃油车家庭','纯电车家庭']):
 a=9.5/(L*(2.7+c));b=14.45/(L*(2.7+c))
 for low,hi,col in zip([0,a,b],[a,b,7],pal):ax.fill_betweenx(L,low,hi,color=col)
 ax.plot(a,L,color='#194152');ax.plot(b,L,color='#194152',ls='--');ax.scatter(3,1.5,color='white',edgecolor='black',zorder=4)
 ax.set(title=title,xlim=(1,6),ylim=(1,2),xlabel='家校距离 / km',ylabel='折算系数 λ')
f.legend(handles=[Patch(color=c,label=l) for c,l in zip(pal,['驾车低于两种公交','仅内站低于驾车','两种公交均低于驾车'])],loc='lower center',frameon=False,ncol=3)
save(5)
f,ax=p.subplots(figsize=(9,3.9));f.subplots_adjust(left=.1,right=.98,top=.97,bottom=.3)
pal=['#d0d4da','#edbb96','#b1dcd6','#358c87']
for k in range(1,7):
 edges=[0,60,120,120*k,800]
 for a,b,col in zip(edges,edges[1:],pal):ax.barh(k,b-a,left=a,height=.79,color=col)
 ax.plot(60*(k+1),k,'D',color='#20334a',ms=6)
ax.axvline(225,ls='--',color='#27375b')
ax.set(xlim=(0,400),xticks=[0,60,120,180,225,240,300,360,400],yticks=range(1,7),xlabel='外站步行距离 / m',ylabel='接送小区数')
ax.tick_params(axis='x',labelsize=9)
ax.legend(handles=[Patch(color=c,label=l) for c,l in zip(pal,['双方均不省时','仅家长省时','家长及部分学生省时','家长及全部学生省时'])],ncol=4,fontsize=10,loc='upper center',bbox_to_anchor=(.5,-.24),frameon=False)
save(6)
