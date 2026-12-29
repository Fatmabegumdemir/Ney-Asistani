import os, subprocess, zipfile, shutil
from pathlib import Path
os.chdir(Path(__file__).parent)
sdk=Path(os.getenv("ANDROID_HOME",str(Path.home()/"AppData/Local/Android/Sdk")))
jdk=Path(os.getenv("JBR_HOME","C:/Program Files/Android/Android Studio1/jbr"))
os.environ["JAVA_HOME"]=str(jdk)
bt=sdk/"build-tools/35.0.1"
jar=sdk/"platforms/android-35/android.jar"
def run(*args):subprocess.run(list(map(str,args)),check=True)
for folder in ["classes","dex","assets","res/drawable"]:Path(folder).mkdir(parents=True,exist_ok=True)
shutil.copy("ney.xml","res/drawable/ney.xml")
s=Path("../ney.html").read_text("utf-8-sig")
s=s.replace("</style>", """
body{margin:16px auto;padding:0 14px 36px;font-size:16px}
h1{font-size:32px;margin:4px 0 14px}small{font-size:10px}
article{padding:16px;border-radius:22px}strong{font-size:64px;margin:3px 0}
#msg{min-height:44px;margin:8px 0;font-size:15px}
#health,#lastNote{font-size:12px!important;min-height:18px}
#mode{font-size:14px}aside{margin-top:17px}
.settings{padding:16px!important}main{gap:12px}
button,select{min-height:46px;touch-action:manipulation}
#prediction{margin:0;font-size:14px}
#quick{display:flex;gap:4px;margin-bottom:10px}
#quick button{padding:3px;border-radius:12px;color:#16463e;background:white;font-size:14px}
#quick button.on{background:#16463e;color:white}
</style>""").replace("<main>",'<div id="quick"></div><main>').replace("Tarayıcı otomatik kazancı","Otomatik mikrofon kazancı").replace("Tarayıcıda mikrofon izni ver.","Ayarlar üzerinden mikrofon izni ver.")
s=s.replace("</script>", """
const quick=document.getElementById('quick'),goalSelect=document.getElementById('goal')
for(const n of [-1,0,2,4,5,7,9,11]){
 const btn=document.createElement('button')
 btn.textContent=n<0?'Tümü':names[n]
 btn.value=n
 btn.onclick=()=>{goalSelect.value=n;goalSelect.dispatchEvent(new Event('change'))}
 quick.appendChild(btn)
}
goalSelect.addEventListener('change',()=>{for(const b of quick.children)b.classList.toggle('on',b.value===goalSelect.value)})
goalSelect.dispatchEvent(new Event('change'))
</script>""")
exec(Path("native.py").read_text("utf-8-sig"))
Path("assets/ney.html").write_text(s,"utf8")
run(jdk/"bin/javac.exe","-encoding","UTF-8","--release","8","-cp",jar,"-d","classes","MainActivity.java")
run(bt/"d8.bat","--lib",jar,"--min-api","26","--output","dex",*Path("classes").rglob("*.class"))
run(bt/"aapt.exe","package","-f","-M","AndroidManifest.xml","-A","assets","-S","res","-I",jar,"-F","base.apk")
with zipfile.ZipFile("base.apk","a") as z:z.write("dex/classes.dex","classes.dex")
run(bt/"zipalign.exe","-f","4","base.apk","aligned.apk")
apk="../NeyAsistani.apk"
run(bt/"apksigner.bat","sign","--ks",Path.home()/".android/debug.keystore","--ks-pass","pass:android","--out",apk,"aligned.apk")
run(bt/"apksigner.bat","verify","--verbose",apk)
