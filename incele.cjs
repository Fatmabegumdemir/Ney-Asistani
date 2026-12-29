const fs=require('fs')
const src=fs.readFileSync('ney.html','utf8').split('<script>')[1].split('</script>')[0]
const core=src.slice(0,src.indexOf('const el='))+src.slice(src.indexOf('function chroma'),src.indexOf('function benchmark'))
eval(core+`
const names='Do Do♯ Re Re♯ Mi Fa Fa♯ Sol Sol♯ La La♯ Si'.split(' ')
let rows='',ok=0,n=0
for(let line of fs.readFileSync('kesitler.csv','utf8').trim().split(/\\r?\\n/).slice(1)){
 let [file,,start,end]=line.split(';')
 let b=fs.readFileSync('adaylar/'+file),mid=Math.floor((b.length-44)/4)
 let x=Float32Array.from({length:4096},(_,i)=>{
 let j=44+2*(mid-512+Math.floor(i/4)),q=i%4/4
 return ((1-q)*b.readInt16LE(j)+q*b.readInt16LE(j+2))/32768
 })
 let f=pitch(x,48000),k=predict(chroma(x,440)),m=f?classify(f,440)[0]:-1
 if(f)n++
 if(k===m)ok++
 rows+='<tr><td>'+file.slice(0,2)+' · '+start+'–'+end+' sn<td><audio preload="none" controls src="adaylar/'+file+'"></audio><td>'+(f?f.toFixed(1)+' Hz · '+names[m]:'—')+'<td>'+names[k]+'</tr>'
}
console.log(ok,n)
fs.writeFileSync('Dinle.html','<!doctype html><meta charset=utf-8><title>Ney kayıtları</title><style>body{font:17px system-ui;background:#faf6ed;color:#153f39;margin:4%}td,th{padding:8px;text-align:left;border-bottom:1px solid #ccc}</style><h1>Ney kayıtları</h1><p>V1–V4 dosya saatine göre sıralıdır. 440 Hz konser akorduna göre tahminlerdir. Nota etiketleri doğrulanmadı.</p><table><tr><th>Video ve zaman<th>Kesit<th>Frekans yöntemi<th>KNN</tr>'+rows+'</table>')
`)
