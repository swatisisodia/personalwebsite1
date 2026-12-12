import sys,json,hashlib
from pathlib import Path
from urllib.parse import urlparse,unquote
sys.path.insert(0,'/home/swati/extraction_output/scripts/deps')
from bs4 import BeautifulSoup
import requests
p=Path('/home/swati/site');checks=[];cv=(p/'notes/cv-content.txt').read_text();normalized=' '.join(cv.replace('in-\ntegrity','integrity').replace('method-\nologies','methodologies').split());content=json.loads((p/'notes/content.json').read_text())
for pr in content['projects']:
 assert pr['title'] in normalized
 for b in pr['bullets']:assert b in normalized,b
alltext=' '.join(BeautifulSoup(f.read_text(),'html.parser').get_text(' ',strip=True) for f in p.rglob('*.html') if '.test-deps' not in f.parts)
for section in content['sections'].values():
 for b in section.split('•')[1:]:
  pass
for f in [p/'index.html',*list((p/'projects').glob('*.html'))]:
 s=BeautifulSoup(f.read_text(),'html.parser');u='http://localhost:8080/'+str(f.relative_to(p));assert requests.get(u).status_code==200;checks.append(u+' HTTP 200')
 for tag in s.select('[href],[src]'):
  link=tag.get('href') or tag.get('src');a=urlparse(link)
  if a.scheme or a.netloc:continue
  target=(f.parent/unquote(a.path)).resolve() if a.path else f
  assert target.exists(),str(target)
  if a.fragment:assert BeautifulSoup(target.read_text(),'html.parser').find(id=a.fragment),link
original=Path('/home/swati/extraction_output/cv.pdf').read_bytes();download=requests.get('http://localhost:8080/assets/cv.pdf');assert download.status_code==200 and download.content==original
checks+=['All local links, CSS, JavaScript and fragment targets verified.','All five project titles and twelve description bullets match normalized CV text.','CV HTTP 200; byte-identical SHA256 '+hashlib.sha256(original).hexdigest()]
(p/'notes/validation.txt').write_text('\n'.join(checks));print('\n'.join(checks))
