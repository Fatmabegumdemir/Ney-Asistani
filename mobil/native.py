s=s.replace('<label>Ses girişi','<label hidden>Ses girişi').replace('<label style="display:block;margin-bottom:12px"><input id="gain"','<label hidden><input id="gain"')
s=s.replace('Dinlemeyi başlatınca mikrofonlar listelenir.','Android mikrofonu · Ses telefonda işlenir.')
s=s.replace('micSource?.disconnect();micSource=null','NeyMic.end()').replace('stream?.getTracks().forEach(t=>t.stop());stream=null;ctx?.close();ctx=null','stream=null')
a=s.index(' ctx=new AudioContext(')
b=s.index(' let stats=',a)
s=s[:a]+"""
 stream=true
 let silent=0,last='',stale=0
 const bins=new Float32Array(150)
 NeyMic.begin()
 function failure(message){stop();clearReading(message)}
"""+s[b:]
s=s.replace(" a.getFloatTimeDomainData(x)", """
 const status=NeyMic.state()
 if(status==='WAIT')return
 if(status==='DENIED')return failure('Mikrofon izni gerekli. Ayarlar → Uygulamalar → Ney Asistanı → İzinler → Mikrofon')
 if(!status.startsWith('OK'))return failure('Android mikrofonu başlatamadı ('+status+'). Diğer kayıt uygulamalarını kapatıp tekrar dene.')
 const data=NeyMic.read()
 if(!data||data===last){
  if(++stale>80)failure('Mikrofondan yeni veri gelmiyor. Android mikrofon erişimini kontrol et.')
  return
 }
 stale=0;last=data
 const pcm=atob(data.slice(data.indexOf(':')+1))
 for(let i=0;i<4096;i++){
  const v=pcm.charCodeAt(2*i)+256*pcm.charCodeAt(2*i+1)
  x[i]=(v>=32768?v-65536:v)/32768
 }
 el('activeMic').textContent='Android mikrofonu · '+status.slice(2)+' Hz'
""")
s=s.replace("track.muted||ctx.state!=='running'?'Mikrofon akışı durdu':","")
s=s.replace("a.getFloatFrequencyData(bins)", """const y=new Float32Array(1024)
  for(let i=0;i<1024;i++){
   const j=4*i
   y[i]=(x[j]+x[j+1]+x[j+2]+x[j+3])*.25*(.5-.5*Math.cos(2*Math.PI*i/1024))
  }
  for(let k=0;k<bins.length;k++){
   let c=2*Math.cos(2*Math.PI*k/1024),u=0,v=0
   for(let i=0;i<1024;i++){const z=y[i]+c*u-v;v=u;u=z}
   bins[k]=10*Math.log10(Math.max(1e-16,(u*u+v*v-c*u*v)/1048576))
  }""")
s=s.replace('Giriş çok zayıf. Üflüyorsan başka bir mikrofon dene.','Ses çok düşük. Android mikrofon erişimini ve Bluetooth bağlantısını kontrol et.')
s=s.replace("el('start').textContent='Durdur';clearReading('Dinliyorum…')","el('start').textContent='Durdur';clearReading('Mikrofon açılıyor…')")
s=s.replace('Mikrofon açılamadı. Varsayılan girişle tekrar dene.',"Android bağlantı hatası: '+e.message+'")
s=s.replace('Ney Asistanı</h1>', 'Ney Asistanı <small>1.1</small></h1>')
