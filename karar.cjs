const fs=require('fs'),assert=require('assert'),src=fs.readFileSync('ney.html','utf8').split('<script>')[1].split('</script>')[0]
const {livePitch,makeTracker}=new Function(src.slice(0,src.indexOf('const el='))+';return {livePitch,makeTracker}')()
let track=makeTracker(),last
function feed(f,n){while(n--)last=track(f,440,f===440?9:11);return last?.k}
assert.equal(feed(440,3),9)
assert.equal(feed(494,2),9)
assert.equal(feed(440,5),9)
assert.equal(feed(0,8),9)
assert.equal(feed(440,1),9)
assert.equal(feed(494,5),11)
assert.equal(feed(0,11),undefined)
let seed=32
for(let j=0;j<120;j++){
 let x=Float32Array.from({length:4096},()=>.01*((seed=seed*16807%2147483647)/2147483647-.5))
 assert(!track(livePitch(x,.00008).f,440,0))
}
if(fs.existsSync('referans'))for(const [name,k] of Object.entries({neva:2,huseyni:4,acem:5,evc:6,gerdaniye:7,nimsehnaz:8,muhayyer:9})){
 let buf=fs.readFileSync('referans/'+name+'.pcm'),t=makeTracker(),hits=0,miss=0,wrong=0
 for(let i=48000;i<buf.length/2-48000;i+=1440){
  let x=Float32Array.from({length:4096},(_,j)=>buf.readInt16LE((i+j)*2)/32768)
  let v=t(livePitch(x,.00008).f,493.88,k)
  if(!v)miss++;else if(v.k===k)hits++;else wrong++
 }
 console.log(name,hits,miss,wrong)
 assert(hits>wrong)
}
