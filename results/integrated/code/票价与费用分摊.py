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
 for ext in ['png','pdf']:p.savefig(f'图5-{i}.'+ext,bbox_inches='tight',dpi=320)
cars=[.6416,.3571]; titles=['燃油车家庭','纯电车家庭']
def fare(c,d=3,a=1.5,b=1.5,x=225,t=1,w=3,V=54):
 g=d*(a*3*V/60+b*c)
 return g-(x/30+w)*V/60,g-(2*t+w)*V/60
def need(cost,f):
 return np.nan if f<0 else max(cost-f,0)
assert np.allclose([fare(c) for c in cars],[[5.5872,10.5372],[4.30695,9.25695]])
write('行程与票价','能源单价 家校km 时间系数 里程系数 外站持平票价 内站持平票价',((*q,*fare(*q)) for q in product(cars,np.arange(1,6.01,.1),np.linspace(1,2,21),np.linspace(1,2,21))))
write('服务与票价','能源单价 外站米 内站分钟 候车分钟 时间价值元每小时 外站持平票价 内站持平票价',((c,x,t,w,v,*fare(c,x=x,t=t,w=w,V=v)) for c,x,t,w,v in product(cars,range(0,401,5),np.arange(0,3.1,.5),[1,2,3,5,10],[20,40,54,80,100])))
write('班次收支','总公里 乘车人数 票价 班次成本 人均成本 票款收入 班次缺口 人均缺口',((l,n,f,30+6*l,(30+6*l)/n,n*f,max(0,30+6*l-n*f),max(0,(30+6*l)/n-f)) for l,n,f in product(range(5,21),range(3,21),range(13))))
def subsidy():
 for c,x,cost,extra in product(cars,range(0,401,5),range(5,31),np.arange(0,10.01,.5)):
  o,i=fare(c,x=x);a=need(cost,o);b=need(cost+extra,i)
  yield c,x,cost,extra,o,i,a,b,b-a
write('补贴下界','能源单价 外站米 外站人均成本 进区附加成本 外站持平票价 内站持平票价 外站最低补贴 内站最低补贴 补贴变化',subsidy())
pal=['#a4c5df','#89cbbb','#f2c9ad']; ink='#17384d'
def pair():
 return p.subplots(1,2,figsize=(9.2,3.6),layout='constrained')
f,axs=pair();d=np.linspace(1,6,200)
for ax,c,title in zip(axs,cars,titles):
 o,i=fare(c,d);z=np.linspace(0,12,150)
 ax.contourf(d,z,(z[:,None]>o).astype(int)+(z[:,None]>i),levels=[-.5,.5,1.5,2.5],colors=pal)
 ax.plot(d,o,color=ink);ax.plot(d,i,'--',color=ink)
 ax.scatter(3,5,color='white',edgecolor='black',zorder=5)
 ax.set(title=title,xlabel='家校距离 / km',ylabel='实付票价 / 元',ylim=(0,12),xlim=(1,6))
 for x,y,t in [(2,9,'均不占优'),(2.6,5,'仅内站'),(4.8,2,'两者均占优')]:ax.text(x,y,t,ha='center',fontsize=9)
save(1)
f=p.figure(figsize=(9.6,4));D,A=np.meshgrid(np.linspace(1,6,81),np.linspace(1,2,61))
for j,c in enumerate(cars):
 ax=f.add_subplot(1,2,j+1,projection='3d');z= fare(c,D,A,A)[0]
 ax.plot_surface(D,A,z,cmap='RdBu',vmin=-20,vmax=30,alpha=.94)
 for off in [-9,None]:
  ax.contour(D,A,z,levels=[0,5],colors=['#9a3517',ink],linewidths=2,offset=off)
 ax.set(xlabel='家校距离 / km',ylabel='折算系数 λ',zlabel='持平票价 / 元',title=titles[j],zlim=(-9,32));ax.tick_params(labelsize=9,pad=0);ax.view_init(24,-58)
f.subplots_adjust(left=0,right=.94,wspace=.19);save(2)
f,axs=p.subplots(1,2,figsize=(9,2.95),layout='constrained')
X,Y=np.meshgrid(np.arange(401),np.linspace(0,12,121))
for ax,c,title in zip(axs,cars,titles):
 z=fare(c,x=X)[0]-Y
 ax.contourf(X,Y,z,levels=80,cmap='RdBu',vmin=-12,vmax=12)
 m=ax.contour(X,Y,z,levels=[-6,-3,0,3,6],colors=ink,linewidths=[.8,.8,2,.8,.8]);ax.clabel(m,fmt='%d')
 ax.scatter(225,5,facecolor='white',edgecolor='black',zorder=5);ax.set(title=title,xlabel='外站距离 / m',ylabel='实付票价 / 元')
save(3)
f,ax=p.subplots(figsize=(8,2.1),layout='constrained')
bars=ax.barh(['少等1分钟','外站近50米','少等2分钟','外站近100米','外站225米改内站1分钟'],[.9,1.5,1.8,3,4.95],color='#217d80')
ax.bar_label(bars,fmt='%.2f',padding=4);ax.set(xlim=(0,5.6),xlabel='等效降价金额 / 元');save(4)
def heat(i,X,Y,Z,xl,yl):
 f,ax=p.subplots(figsize=(8,3.3),layout='constrained')
 ax.imshow(Z,origin='lower',aspect='auto',cmap='Blues',vmin=0)
 for (j,k),v in np.ndenumerate(Z):ax.text(k,j,f'{v:.1f}',ha='center',va='center',color='white' if v>Z.max()*.55 else ink)
 ax.set(xticks=range(len(X)),xticklabels=X,yticks=range(len(Y)),yticklabels=Y,xlabel=xl,ylabel=yl);save(i)
N=np.array([3,4,5,6,8,10,12,15,18,20]);L=np.arange(5,21,3);F=np.array([0,3,4,5,6,8,10,12])
heat(5,N,L,(30+6*L[:,None])/N,'实际乘车人数 / 人','班次总里程 / km')
heat(6,N,F,np.maximum(0,90/N-F[:,None]),'实际乘车人数 / 人','实付票价 / 元')
f,axs=pair()
for ax,c,title in zip(axs,cars,titles):
 x=np.linspace(0,400,401);o,i=fare(c,x=x);b=i-o
 ax.fill_between(x,0,b,where=o>=0,color=pal[1]);ax.fill_between(x,b,11,where=o>=0,color=pal[2])
 ax.plot(x,np.where(o>=0,b,np.nan),color=ink);ax.axvspan((fare(c,x=0)[0])/.03,400,color='#d2d4d6')
 ax.scatter(225,3,facecolor='white',edgecolor='black');ax.set(title=title,xlim=(0,400),ylim=(0,10),xlabel='外站距离 / m',ylabel='进区增加的人均成本 / 元')
 ax.text(30,7.5,'最低补贴增加');ax.text(210,1,'最低补贴减少')
save(7)
f,ax=p.subplots(figsize=(8.6,3.45),layout='constrained')
fa=np.array([5,5,6,7.2,4,8,4,9]);su=np.tile([15,18],4)-fa;pos=[0,1,2.5,3.5,5,6,7.5,8.5]
for bot,val,col,lab in [(0,fa,'#216395','家庭支付'),(fa,su,'#8acabc','政府补贴')]:
 bar=ax.bar(pos,val,bottom=bot,color=col,label=lab);ax.bar_label(bar,label_type='center',fmt='%g',color='white' if lab=='家庭支付' else ink)
ax.set(xticks=pos,xticklabels=['外站','内站']*4,ylim=(0,22),ylabel='每人次费用 / 元')
for x,t in zip([.5,3,5.5,8],['统一5元','补贴60%','分设4元和8元','分设4元和9元']):ax.text(x,19,t,ha='center',fontsize=10)
ax.legend(ncol=2,frameon=False,loc='lower center',bbox_to_anchor=(.5,1));save(8)
write('方案','方案 设站 票价 补贴 相较燃油车省元 相较纯电车省元',((j//2+1,['外','内'][j%2],v,su[j],*[fare(c)[j%2]-v for c in cars]) for j,v in enumerate(fa)))
write('票价边界','单位能源费 票价 外站持平公里 内站持平公里',((c,f,(f+9.45)/(1.5*(2.7+c)),(f+4.5)/(1.5*(2.7+c))) for c,f in product(cars,range(13))))
write('延误检验','方案 设站 票价 多等秒 相较燃油车省元 相较纯电车省元',((j//2+1,['外','内'][j%2],v,sec,*[fare(c)[j%2]-v-.9*sec/60 for c in cars]) for j,v in enumerate(fa) for sec in range(121)))
for c in cars:
 for d,a,b in product([1,2,3,4,5,6],[1,1.5,2],[1,1.5,2]):
  o,i=fare(c,d,a,b)
  assert np.isclose(i-o,4.95)
  assert np.isclose(o-5,d*(2.7*a+b*c)-14.45)
assert np.isclose(need(18,fare(cars[1])[1])-need(15,fare(cars[1])[0]),-1.95)
assert np.isnan(need(15,fare(cars[1],2)[0]))
assert np.allclose(fa+su,np.tile([15,18],4))
print('通过费用差、补贴与收支平衡校验')
