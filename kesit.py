import numpy as np, subprocess, imageio_ffmpeg, wave, csv
from pathlib import Path
out=Path('adaylar')
out.mkdir(exist_ok=True)
with open('kesitler.csv','w',newline='',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';')
 w.writerow(['Kesit','Video','Başlangıç sn','Bitiş sn','Hz','Doğrulanmış nota'])
 for j,p in enumerate(sorted(Path('.').glob('WhatsApp*.mp4')),1):
  raw=subprocess.check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',str(p),'-ac','1','-ar','12000','-f','s16le','-'])
  x=np.frombuffer(raw,'<i2').astype(float)
  peaks=[]
  for t in range(0,len(x)-1200,600):
   a=x[t:t+1200]
   y=abs(np.fft.rfft(a*np.hanning(1200),12000))[:4000]
   k=y[160:1250].argmax()+160
   peaks.append(k if a.std()>45 and np.linalg.norm(y[k-17:k+18])>.55*np.linalg.norm(y) else 0)
  i=0;clips=[]
  while i<len(peaks):
   b=i;i+=1
   if not peaks[b]:continue
   while i<len(peaks) and abs(peaks[i]/peaks[b]-1)<.017:i+=1
   if i-b<9:continue
   f=int(np.median(peaks[b:i]))
   name=f'V{j}_{b*50}ms.wav'
   with wave.open(str(out/name),'wb') as wav:
    wav.setparams((1,2,12000,0,'NONE','NONE'));wav.writeframes(raw[b*1200:(i+1)*1200])
   w.writerow([name,p.name,b/20,(i+1)/20,f,''])
   clips.append((i-b,f))
  print(j,round(len(x)/12000,1),len(clips),sorted(clips,reverse=True)[:6])
