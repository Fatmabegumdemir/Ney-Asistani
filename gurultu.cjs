const fs=require('fs'),src=fs.readFileSync('ney.html','utf8').split('<script>')[1].split('</script>')[0]
const {livePitch,spectralPitch}=new Function(src.slice(0,src.indexOf('const el='))+';return {livePitch,spectralPitch}')()
let seed=42
const N=4096,w=2*Math.PI/N
const kernel=Array.from({length:142},(_,k)=>Float64Array.from({length:N},(_,j)=>Math.cos(w*k*j)))
const sine=Array.from({length:142},(_,k)=>Float64Array.from({length:N},(_,j)=>Math.sin(w*k*j)))
for(let f of [0,330,494,660,880]){
 let old=0,extra=0,wrong=0
 for(let n=0;n<20;n++){
  let x=Float32Array.from({length:N},(_,j)=>.002*Math.sin(2*Math.PI*f*j/48000)+.02*((seed=seed*16807%2147483647)/2147483647-.5))
  let a=livePitch(x,.00008).f
  if(!a){
   for(let i=0;i<N;i++)x[i]*=.42-.5*Math.cos(w*i)+.08*Math.cos(2*w*i)
   const bins=kernel.map((c,k)=>{
    let r=0,i=0
    for(let j=0;j<N;j++){r+=x[j]*c[j];i+=x[j]*sine[k][j]}
    return 20*Math.log10(Math.hypot(r,i)/N)
   })
   a=spectralPitch(bins)
   if(a&&Math.abs(a-f)<f*.025)extra++
  }else if(Math.abs(a-f)<f*.025)old++
  if(a&&Math.abs(a-f)>=f*.025)wrong++
 }
 console.log(f,old,extra,wrong)
}
