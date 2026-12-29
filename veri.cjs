const fs=require('fs')
const src=fs.readFileSync('ney.html','utf8').split('<script>')[1].split('</script>')[0]
const core=src.slice(0,src.indexOf('const el='))+src.slice(src.indexOf('function chroma'),src.indexOf('function benchmark'))
const {examples,training}=new Function(core+';return {examples,training}')()
const clean=rows=>rows.map(({v,label})=>({v,label}))
fs.writeFileSync('ozellikler.json', JSON.stringify([clean(training.concat(require('./model.json'))),clean(examples(true)),clean(require('./referans.json'))]))
