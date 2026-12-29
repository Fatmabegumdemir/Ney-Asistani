import json, csv, base64, re
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix,precision_recall_fscore_support
root=Path(__file__).resolve().parent
notes='Do Do♯ Re Re♯ Mi Fa Fa♯ Sol Sol♯ La La♯ Si'.split()
def arrays(rows):
 return np.array([r['v'] for r in rows]),np.array([r['label'] for r in rows])
train,synth,real=map(arrays,json.loads((root/'ozellikler.json').read_text()))
assert [len(x) for x,y in (train,synth,real)]==[317,120,7]
models={'KNN':KNeighborsClassifier(5),'SVM':SVC(kernel='rbf',C=1),'Random Forest':RandomForestClassifier(n_estimators=200,random_state=42)}
for model in models.values(): model.fit(*train)
fig,axes=plt.subplots(2,3,figsize=(16,11),layout='constrained')
rows=[];errors=[]
for i,(title,(x,y)) in enumerate([('Sentetik',synth),('Kız ney',real)]):
 for ax,(name,model) in zip(axes[i],models.items()):
  z=model.predict(x)
  p,r,f,_=precision_recall_fscore_support(y,z,labels=np.unique(y),average='macro',zero_division=0)
  hits=int(sum(z==y))
  rows.append([title,name,f'{hits}/{len(y)}',*[round(100*v,2) for v in (hits/len(y),p,r,f)]])
  for j in np.where(z!=y)[0]:errors.append(f'{title} · {name} · {j+1}. örnek · {notes[y[j]]} → {notes[z[j]]}')
  a=confusion_matrix(y,z,labels=range(12))
  ax.imshow(a,cmap='BuGn',vmin=0,vmax=max(a.max(),1))
  ax.set(xticks=range(12),yticks=range(12),xticklabels=notes,yticklabels=notes,xlabel='Tahmin',ylabel='Beklenen')
  ax.tick_params(axis='x',rotation=60)
  ax.set_title(f'{title}  /  {name}     {hits}/{len(y)}',weight='bold')
  for u,v in zip(*np.nonzero(a)):
   ax.text(v,u,a[u,v],ha='center',va='center',color='white' if u==v else '#a52b18',weight='bold')
fig.savefig(root/'matris.png',dpi=135)
cols=['Test','Model','Doğru','Başarı %','Kesinlik %','Duyarlılık %','F1 %']
with (root/'sonuclar.csv').open('w',encoding='utf-8-sig',newline='') as out:
 csv.writer(out,delimiter=';').writerows([cols,*rows])
print(ascii(errors))
html='<details><summary>Üç modelin karşılaştırması</summary><section style="overflow:auto"><h3>Karma eğitim · 317 örnek</h3><p>Bu sabit deneyde üç model aynı verilerle eğitildi. Mikrofon ve üstteki ayarlar yalnızca canlı KNN denemesini ve etkileşimli testleri etkiler.</p><table style="font-size:14px;text-align:left;border-spacing:8px">'
for row in [cols,*rows]:
 html+='<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>'
html+='</table><p>Son üç sütun testte bulunan notaların makro ortalamasıdır. Yedi kayıtta her sınıf tek örnekle temsil edildi.</p>'
for row in rows:
 html+=f'<div>{row[0]} · {row[1]} · {row[2]}</div><div style="background:#ddd;margin:5px 0 12px"><div style="width:{row[3]}%;height:10px;background:#177464"></div></div>'
html+='<h3>Yanlış tahminler</h3>'+'<br>'.join(errors)+'<p>Matrislerde satırlar beklenen notayı, sütunlar tahmini gösterir. Boş hücreler sıfırdır.</p>'
html+='<img alt="Altı karışıklık matrisi" width="1280" src="data:image/png;base64,'+base64.b64encode((root/'matris.png').read_bytes()).decode()+'"></section></details>'
(root/'Karsilastirma.html').write_text('<meta charset=utf-8><title>Ney | Model karşılaştırması</title><body style="font:17px system-ui;margin:4%;color:#123e35">'+html.replace('<details>','<details open>'),encoding='utf8')
page=root/'ney.html'
s=re.sub('<!--rapor-->.*?<!--son-->','',page.read_text(encoding='utf8'),flags=re.S)
marker='<details open><summary>Kız ney'
assert marker in s
page.write_text(s.replace(marker,'<!--rapor-->'+html+'<!--son-->'+marker),encoding='utf8')

