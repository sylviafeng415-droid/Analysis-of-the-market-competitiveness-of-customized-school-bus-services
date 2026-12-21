from pathlib import Path
import os,csv
from itertools import product
import numpy as np,matplotlib.pyplot as p
os.chdir(Path(__file__).parent)
p.rcParams.update({'font.sans-serif':['Microsoft YaHei'],'axes.unicode_minus':False,'font.size':11,'pdf.fonttype':42})
def save(i):
 for e in ['png','pdf']:p.savefig('图'+i+'.'+e,bbox_inches='tight',dpi=320)
 p.close()
def write(n,h,rows):
 with open(n+'.csv','w',encoding='utf-8-sig',newline='') as file:
  z=csv.writer(file);z.writerow(h.split());z.writerows(rows)
def cap(c,V,x=225,w=0):
 return 4.5*c+V/60*(10.5-x/30-w)
cs=[.6416,.3571]
assert np.allclose([cap(c,54) for c in cs],[5.5872,4.30695])
write('时间价值与延误','元每公里 元每小时 外站米 多等分钟 外站持平价 内站持平价 外站5元节省 内站5元节省',((c,v,x,w,cap(c,v,x,w),cap(c,v,60,w),cap(c,v,x,w)-5,cap(c,v,60,w)-5) for c,v,x,w in product(cs,range(20,101),range(0,401,5),[0,1,2])))
f,axs=p.subplots(1,2,figsize=(9.5,3.5),layout='constrained');v=np.arange(20,101)
for ax,x,title in zip(axs,[225,60],['外站步行225 m','内站单程1 min']):
 for c,n,col,ls in zip(cs,['燃油车','纯电车'],['#1a6791','#ad4d1d'],['-','--']):
  z=cap(c,v,x)-5;ax.plot(v,z,lw=2.3,color=col,label=n,ls=ls)
  for u in [36,54,72]:ax.scatter(u,cap(c,u,x)-5,color=col,s=22)
 ax.set(title=title,xlabel='家长时间价值 /（元/h）',ylabel='较驾车节省的广义费用 / 元',xlim=(20,100))
 ax.grid(alpha=.16);ax.axhline(0,color='#193040',lw=1);ax.legend(frameon=False,loc='upper left')
save('3-7')
rows=[]
for b in product([0,1],repeat=3):
 z=[1.75*b[j]-2*sum(b[j+1:]) for j in range(3)]
 rows.append([''.join('内' if i else '外' for i in b),*z,np.mean(z),min(z),5.5*sum(b)/3,4.95*sum(b)/3])
write('八种进区安排','顺序 首站学生 次站学生 末站学生 学生平均节省分钟 最小节省分钟 家长平均节省分钟 每户节省元',rows)
assert sum(a[4]>0 for a in rows)==2 and sum(a[5]>=0 for a in rows)==2
f,ax=p.subplots(figsize=(8.5,3.25),layout='constrained')
for n in range(4):
 r=[a for a in rows if a[0].count('内')==n]
 for j,a in enumerate(r):
  ax.scatter(a[6],a[4],s=55,color='#137766' if a[4]>=0 else '#bc5429');ax.annotate(a[0],(a[6],a[4]),xytext=(8,-4),textcoords='offset points')
ax.axhline(0,color='gray',lw=1,ls='--');ax.set(xlim=(-.3,6.5),ylim=(-1,.8),xticks=[0,5.5/3,11/3,5.5],xticklabels=['0','1.83','3.67','5.50'],xlabel='家长平均节省时间 / min',ylabel='学生平均节省时间 / min');ax.grid(alpha=.15)
save('4-7')
f,ax=p.subplots(figsize=(8,3.25),layout='constrained')
for V,col,ls in zip([36,54,72],['#b75824','#155f93','#197964'],['--','-',':']):
 m=np.linspace(0,3,181)
 ax.plot(m,cap(.3571,V,60,m),label=str(V)+'元/h',lw=2.5,color=col,ls=ls)
for h in [8,9]:ax.axhline(h,ls='--',color='gray',lw=.9)
ax.set(xlim=(0,3),ylim=(4,13),xlabel='内站额外候车时间 / min',ylabel='两类家庭统一票价上限 / 元');ax.legend(ncol=3,frameon=False);save('5-9')
write('票价与补贴边界','时间价值 内站额外秒 外站上限 内站上限 新增班次收入上限差',((v,i,cap(.3571,v),cap(.3571,v,60,i/60),6*v/60*(5.5-i/60)) for v,i in product([36,54,72],range(181))))
