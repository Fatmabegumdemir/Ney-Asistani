const fs=require('fs')
const src=fs.readFileSync('ney.html','utf8').split('<script>')[1].split('</script>')[0]
const core=src.slice(0,src.indexOf('const el='))+src.slice(src.indexOf('function chroma'),src.indexOf('function benchmark'))
const {pitch,classify,chroma,predict,training}=new Function(core+';return {pitch,classify,chroma,predict,training}')()
const names='Do Do♯ Re Re♯ Mi Fa Fa♯ Sol Sol♯ La La♯ Si'.split(' ')
let samples=[],report=['Kesit;Hz;Konser;Kız ney varsayımı;Durum']
for(let line of fs.readFileSync('kesitler.csv','utf8').trim().split(/\r?\n/).slice(1)){
 const file=line.split(';')[0],b=fs.readFileSync('adaylar/'+file)
 let frames=[]
 for(let i=1;i<=5;i++){
  const mid=Math.floor((b.length-44)*i/12)
  const x=Float32Array.from({length:4096},(_,t)=>{
   let j=44+2*(mid-512+Math.floor(t/4)),q=t%4/4
   return ((1-q)*b.readInt16LE(j)+q*b.readInt16LE(j+2))/32768
  })
  let f=pitch(x,48000)
  if(f)frames.push({f,x})
 }
 frames.sort((a,b)=>a.f-b.f)
 let reason='Yetersiz sinyal',notes=['','','']
 if(frames.length>=4){
  let {x,f}=frames[Math.floor(frames.length/2)],v=chroma(x,493.88)
  let [label,c]=classify(f,493.88)
  notes=[f.toFixed(2),names[classify(f,440)[0]],names[label]]
  reason=1200*Math.log2(frames.at(-1).f/frames[0].f)>40?'Değişken perde':Math.abs(c)>30?'Sınırda':v[label]<.65?'Zayıf temel bileşen':'Otomatik etiket'
  if(reason==='Otomatik etiket')samples.push({label,v:v.map(z=>+z.toFixed(6)),file})
 }
 report.push([file,...notes,reason].join(';'))
}
fs.writeFileSync('etiketler.csv','\ufeff'+report.join('\r\n'))
fs.writeFileSync('model.json',JSON.stringify(samples))
console.log(samples.length,names.map((n,i)=>[n,samples.filter(s=>s.label===i).length]))
