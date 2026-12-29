const fs=require('fs'),src=fs.readFileSync('ney.html','utf8').split('<script>')[1].split('</script>')[0]
const {livePitch,pitch}=new Function(src.slice(0,src.indexOf('function classify'))+';return {livePitch,pitch}')()
let seed=99
for(let amp of [.08,.0025,0]){
 let times=[],old=[],falsePos=0
 for(let hz of [220,330,494,660,988]){
  let x=Float32Array.from({length:24000},(_,j)=>amp*Math.sin(2*Math.PI*j*hz/48000)+(amp?.002:.02)*((seed=seed*16807%2147483647)/2147483647-.5))
  let count=0
  for(let ms=30;ms<=450;ms+=30){
   let y=new Float32Array(4096),end=ms*48
   y.set(x.slice(Math.max(0,end-4096),end),Math.max(0,4096-end))
   let f=livePitch(y,.001).f
   if(!amp&&f)falsePos++
   if(times.length<([220,330,494,660,988].indexOf(hz)+1)&&Math.abs(f-hz)<hz*.01)times.push(ms)
   if(ms%90===0){count=pitch(y,48000)?count+1:0;if(count===3)old.push(ms)}
  }
 }
 console.log(amp,times,old,falsePos)
 if(amp?times.length!==5:falsePos)throw Error('test')
}
