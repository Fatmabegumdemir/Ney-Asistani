import json,subprocess,imageio_ffmpeg,statistics
from pypdf import PdfReader
from pathlib import Path
out=Path('referans');out.mkdir(exist_ok=True)
for i,p in enumerate(PdfReader('kaynak11.pdf').pages,1):
 for a in p.annotations or []:
  fs=a.get_object().get('/FS')
  if not fs:continue
  fs=fs.get_object()
  name=fs['/F']
  if '_kiz_' not in name or 'mab' in name:continue
  data=fs['/EF']['/F'].get_data()
  raw=subprocess.check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i','pipe:0','-ac','1','-ar','48000','-f','s16le','-'],input=data)
  (out/(name.split('_')[-1][:-4]+'.pcm')).write_bytes(raw)
  print(i,name,len(raw))
a=json.load(open('otmm.json'))
print(len(a),len(set(x['makam'] for x in a)),sum(x['verified']==True for x in a))
m=json.load(open('hicaz.json'))
d=[abs(x['performed_interval']['value']-x['theoretical_interval']['value']) for x in m.values() if x.get('performed_interval') and x.get('theoretical_interval')]
print(len(d),statistics.median(d),sum(x>15.0001 for x in d))
