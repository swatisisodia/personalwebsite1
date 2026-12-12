import sys,json
from pathlib import Path
sys.path.insert(0,'/home/swati/site/.test-deps')
from playwright.sync_api import sync_playwright
p=Path('/home/swati/site');out=p/'notes/screenshots';out.mkdir(exist_ok=True);results=[];errors=[]
with sync_playwright() as w:
 browser=w.chromium.launch(executable_path='/home/swati/.cache/ms-playwright/chromium-1259/chrome-linux64/chrome',headless=True,args=['--no-sandbox'])
 page=browser.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
 for width in [375,768,1280]:
  page.set_viewport_size({'width':width,'height':900})
  for f in [p/'index.html',*sorted((p/'projects').glob('*.html'))]:
   r=page.goto('http://localhost:8080/'+str(f.relative_to(p)));assert r.status==200
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,f.name)
   assert page.locator('h1').count()==1
   results.append(f'{width}px {f.name}: HTTP 200, no horizontal overflow, one H1')
  page.goto('http://localhost:8080/');page.screenshot(path=str(out/f'home-{width}.png'),full_page=True)
  if width==375:
   page.locator('.menu').click();assert page.locator('nav').is_visible();page.locator('nav a').first.click();assert not page.locator('nav').is_visible()
  page.locator('[data-filter]').nth(1).click();assert page.locator('.project:not([hidden])').count()==1
  page.locator('[data-filter]').first.click();assert page.locator('.project:not([hidden])').count()==5
 page.goto('http://localhost:8080/projects/secure-file-vault-privacy-protection.html');page.screenshot(path=str(out/'project-desktop.png'),full_page=True)
 assert not errors,errors
 results.append('Mobile menu, all-project/category filters, JavaScript console: PASS')
 browser.close()
(p/'notes/browser-validation.txt').write_text('\n'.join(results));print('\n'.join(results))
