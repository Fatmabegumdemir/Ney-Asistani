const s=require('fs').readFileSync('ney.html','utf8').split('<script>')[1].split('</script>')[0]
const elements={}
global.document={getElementById:id=>elements[id]??={add(){}}}
global.Option=class{}
global.window={addEventListener(){}}
eval(s+`
for(const checked of [false,true]){
 el('mixed').checked=checked
 el("external").onclick();console.log(el("scores").textContent.slice(-9));console.log(checked,benchmark().split(String.fromCharCode(10)).at(-1))
}
if(JSON.stringify(real)!==require('fs').readFileSync('model.json','utf8'))throw Error('Model farklı')
`)

