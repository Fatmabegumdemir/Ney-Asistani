const fs=require('fs'),src=fs.readFileSync('mobil/assets/ney.html','utf8').split('<script>')[1].split('</script>')[0]
const els={}
function element(){return {style:{},add(){},children:[],classList:{toggle(){}},appendChild(x){this.children.push(x)},addEventListener(k,f){this[k]=f},dispatchEvent(e){this[e.type]()}}}
global.document={getElementById:id=>els[id]??=element(),createElement:element}
global.Option=class{}
global.window={addEventListener(){}}
eval(src+';quick.children[5].onclick();if(goalSelect.value!==7)throw Error();el("mixed").checked=true;el("external").onclick();console.log(el("scores").textContent.slice(-9),benchmark().split(String.fromCharCode(10)).at(-1))')
const assert=require('assert')
let tick,seq=0,status='OK48000'
global.NeyMic={begin(){},end(){},state(){return status},read(){
 const b=Buffer.alloc(8192)
 for(let i=0;i<4096;i++)b.writeInt16LE(Math.round(2000*Math.sin(i*494*2*Math.PI/48000)),2*i)
 return (++seq)+':'+b.toString('base64')
}}
global.setInterval=fn=>{tick=fn;return 1}
global.clearInterval=()=>{}
eval(src+`
el('ref').value=493.88;el('goal').value=-1;el('sensitivity').value=0
el('start').onclick()
for(let j=0;j<10;j++)tick()
console.log(el('note').textContent,el('hz').textContent)
assert.equal(el('note').textContent,'La')
status='DENIED';tick()
assert(el('msg').textContent.includes('izni gerekli'))
`)

