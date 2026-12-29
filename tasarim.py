from pathlib import Path
import re,json
p=Path("ney.html")
s=p.read_text('utf-8-sig')
if '<header>' not in s:
 Path('arayuz-oncesi.html').write_text(s,'utf8')
s=Path('arayuz-oncesi.html').read_text('utf8')
def take(a,b):return s[s.index(a):s.index(b,s.index(a))]
top=take('<!doctype','<style>')
controls=take('<label>Ses girişi','<p><b id="prediction">').split('<label>Hedef nota')[0]
goal='<label>Hedef nota'+take(' <select id="goal"','</label>')+'</label>'
ticks=''.join(f'<path transform="rotate({i*1.36} 200 185)" d="M200 16v{18 if i%10==0 else 11 if i%5==0 else 5}" stroke="{"#ffd38d" if abs(i)<=15 else "#9bc1b7"}" stroke-width="{2.4 if i%5==0 else 1}"/>' for i in range(-50,51))
styles="""
*{box-sizing:border-box}body{margin:0 auto;background:#f5f4ed;color:#163d36;font:16px/1.45 'Segoe UI',sans-serif;max-width:1120px;padding:0 28px 42px}
header,.brand,.row,nav,.preset,.notes{display:flex;align-items:center;justify-content:space-between;gap:10px}
header{padding:19px 0;border-bottom:1px solid #d6ddd4;margin-bottom:25px}
.brand{font: bold 27px Georgia}.brand svg{background:#124d42;border-radius:13px;padding:5px}
header a{font-weight:600;text-decoration:none;padding:9px 14px;border-radius:24px}a{color:#205c50}
header a:first-child{background:#dfece2}main{display:grid;grid-template-columns:1.45fr 1fr;gap:22px;align-items:start}
article,.settings,body>details{min-width:0;border-radius:24px;padding:25px 30px;box-shadow:0 7px 25px #17362708}
article{background:radial-gradient(ellipse at 50% 20%,#205f52,#0a3731 75%);color:#edf7ee;text-align:center}
.settings,body>details{background:#fffefa;border:1px solid #dde1d7}
h2{font:30px Georgia;margin:32px 0 16px}.settings h2{font-size:24px;margin:0}
.row{font-size:14px;color:#c3ded6}.row b{letter-spacing:2px;font-size:12px}
#dial{position:relative;max-width:480px;margin:6px auto 0}#dial svg{width:100%;display:block}
#dial div{position:absolute;left:0;right:0;bottom:2%;font-size:clamp(14px,1.45vw,17px)}
strong{display:block;font:clamp(58px,7.6vw,94px)/1.1 Georgia;color:#ffe0a5}
#pin{position:absolute;inset:0 0 0 0;transform-origin:50% 92.5%;transition:transform .11s}
#pin:before{content:"";position:absolute;background:#fff;left:49.55%;top:4%;width:.9%;height:17%;border-radius:5px;box-shadow:0 0 9px #ffecca}
nav{color:#c3ded6;font-size:14px;padding:0 5%}nav span:nth-child(2){color:#ffdf9d}
#msg{margin:15px 0;min-height:24px;font-weight:600}#lastNote{font-size:13px;min-height:20px;color:#d0e6da}
#prediction{font-size:15px;font-weight:500}#start{display:flex;justify-content:center;align-items:center;gap:12px;background:#ffda93;color:#173b32;min-height:54px;margin:18px 0}
#start:before{content:'';width:11px;height:11px;background:currentColor;border-radius:50%}
#start.running:before{border-radius:2px}
button,select,input{border:1px solid #cfdad2;border-radius:12px;padding:11px;font:inherit;max-width:100%;background:#fff;color:inherit;accent-color:#186052}
button,summary,select{cursor:pointer}button{background:#155744;color:white;font-weight:600;width:100%;border:0}
button:hover{filter:brightness(.95)}button:focus-visible,summary:focus-visible{outline:3px solid #ba8832}
.mic{font-size:13px;color:#cfe5dc;display:flex;align-items:center;gap:8px}meter{flex:1;min-width:30px}
#health{font-size:12px;min-height:19px;margin-top:7px;color:#c3ded6}
.settings label{display:block;margin:13px 0 6px;font-weight:600;font-size:15px}
select{display:block;width:100%;margin:6px 0;background:#fafaf6;font-weight:400}
.notes,.preset{gap:5px}.notes button,.preset button{background:#edf2eb;color:#205046;font-size:14px;padding:11px 2px}
.notes button.on,.preset button.on{background:#155744;color:white}
summary{font-weight:650}.settings details{margin-top:18px;padding-top:16px;border-top:1px solid #dde1d7}
.settings summary{margin-bottom:8px}#info,#activeMic,details p,footer{font-size:14px;color:#4b645d;overflow-wrap:anywhere}
#ref{width:115px}.settings input[type=checkbox]{width:17px!important;height:17px;vertical-align:middle}
body>details{border-radius:15px;padding:18px 22px;margin:10px 0}hr{display:none}body>details img{max-width:100%;height:auto}
pre{background:#eff3ed;border-radius:12px;padding:14px;font-size:14px}pre:empty{display:none}footer{margin-top:26px}
@media(max-width:800px){body{padding:0 12px 28px}main{grid-template-columns:1fr;gap:14px}header{margin-bottom:14px;padding:12px 0}.brand{font-size:22px}.brand svg{width:36px;height:36px}header a{font-size:14px;padding:7px}header a:first-child{display:none}article,.settings{padding:18px;border-radius:20px}#dial{max-width:370px}#msg{margin:10px 0}#start{margin:12px 0}strong{font-size:18vw;max-height:96px;font-size:min(18vw,82px)}.row{font-size:12px}.row b{letter-spacing:1px}.settings label{font-size:16px}.notes button{min-height:44px}body>details img{min-width:760px}}
"""
out=top+'<style>'+styles+'''</style>
<header><div class="brand"><svg width="44" height="44" viewBox="0 0 40 40" aria-hidden="true"><g transform="rotate(32 20 20)"><path d="M16 2h8v3h-1v33h-6V5h-1Z" fill="#ffdb99"/><path d="M20 11v2m0 3v2m0 3v2m0 3v2" stroke="#124d42" stroke-width="2.5"/></g></svg>Ney Asistanı</div><div><a href="#calis">Alıştırma</a><a href="#testler">Model ve testler ↓</a></div></header>
<main id="calis"><article><div class="row"><b>CANLI AKORT</b><span id="mode">Kız ney · La 493,88 Hz</span></div>
<div id="dial"><svg viewBox="0 0 400 200" aria-hidden="true">'''+ticks+'''</svg><i id="pin" hidden></i><div><strong id="note">—</strong><span id="hz">— Hz</span></div></div>
<nav><span>Pes</span><span>±15 sent</span><span>Tiz</span></nav>
<p id="msg" aria-live="polite">Dinlemeyi başlat ve tek bir nota üfle.</p>
<b id="prediction">KNN · Ses bekleniyor</b><div id="lastNote"></div>
<button id="start">Dinlemeyi başlat</button>
<label class="mic">Mikrofon <meter id="level" min="0" max="1" value="0"></meter><span id="db">—</span></label>
<div id="health">Mikrofon kapalı</div></article>
<section class="settings"><h2>Çalışma ayarları</h2>'''+goal+'''
<div class="notes" id="notes"></div>
<label>La referansı</label><div class="preset" id="preset"><button value="493.88">Kız ney · 493,88 Hz</button><button value="440">Konser · 440 Hz</button></div>
<details><summary>Özel akort</summary>'''+take('<label>Referans La','</section></main>')+'''
<details open><summary>Mikrofon ayarları</summary>'''+controls+'''</details>
<details><summary>Model ayarları</summary>'''+take('<label><input style="width:auto" id="mixed"','<details><summary>Dersindeki')+'''</details>
</section></main><h2 id="testler">Model ve testler</h2>'''+s[s.index('<!--rapor-->'):]
out=out.replace("el('pin').style.left=Math.min(100,Math.max(0,50+c))+'%'","el('pin').style.transform='rotate('+Math.max(-68,Math.min(68,c*1.36))+'deg)'")
out=out.replace("el('start').textContent='Durdur'","el('start').classList.add('running');el('start').textContent='Durdur'").replace("el('start').textContent='Dinlemeyi başlat'","el('start').classList.remove('running');el('start').textContent='Dinlemeyi başlat'")
out=out.replace('</script>',"""if(document.createElement){
 const goal=el('goal'),ref=el('ref')
 for(const k of [0,2,4,5,7,9,11]){
  const b=document.createElement('button')
  b.value=k;b.textContent=names[k];b.onclick=()=>{goal.value=+goal.value===k?-1:k;goal.onchange()}
  el('notes').appendChild(b)
 }
 goal.onchange=()=>{for(const b of el('notes').children){b.classList.toggle('on',goal.value===b.value);b.setAttribute('aria-pressed',goal.value===b.value)}}
 ref.oninput=()=>{
  let r=+ref.value
  el('mode').textContent=(r===493.88?'Kız ney':r===440?'Konser':'Özel')+' · La '+r.toLocaleString('tr-TR')+' Hz'
  for(const b of el('preset').children){b.classList.toggle('on',+b.value===r);b.setAttribute('aria-pressed',+b.value===r)}
 }
 for(const b of el('preset').children)b.onclick=()=>{ref.value=b.value;ref.oninput()}
 ref.oninput();goal.onchange()
}
</script>""")
p.write_text(out,'utf8')
out=re.sub(r',"file":"[^"]+ms.wav"','',out)
assert 'ms.wav' not in out
Path('Ney-Web/index.html').write_text(out,'utf8')
