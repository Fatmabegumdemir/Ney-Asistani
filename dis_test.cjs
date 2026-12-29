const fs=require('fs')
const src=fs.readFileSync('ney.html','utf8').split('<script>')[1].split('</script>')[0]
const core=src.slice(0,src.indexOf('const el='))+src.slice(src.indexOf('function chroma'),src.indexOf('function benchmark'))
const {pitch,classify,chroma,predict,training}=new Function(core+';return {pitch,classify,chroma,predict,training}')()
const mixed=training.concat(require('./model.json'))
const names='Do Do♯ Re Re♯ Mi Fa Fa♯ Sol Sol♯ La La♯ Si'.split(' ')
let tests=[];let result=['Perde;Beklenen;Sentetik;Karma;Frekans;Hz']
for(let [name,label] of Object.entries({neva:2,huseyni:4,acem:5,evc:6,gerdaniye:7,nimsehnaz:8,muhayyer:9})){
 const b=fs.readFileSync('referans/'+name+'.pcm')
 const x=Float32Array.from({length:4096},(_,i)=>b.readInt16LE(2*(Math.floor(b.length/4)-2048+i))/32768)
 let f=pitch(x,48000),v=chroma(x,493.88)
 tests.push({name,label,v,f});result.push([name,names[label],names[predict(v)],names[predict(v,mixed)],names[classify(f,493.88)[0]],f.toFixed(2)].join(';'))
}
console.log(result)
fs.writeFileSync('dis_test.csv','\ufeff'+result.join('\r\n'))

fs.writeFileSync('referans.json',JSON.stringify(tests))