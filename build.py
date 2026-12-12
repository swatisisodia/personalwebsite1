from pathlib import Path
import re,json,shutil,html
p=Path('/home/swati/site');t=(p/'notes/cv-content.txt').read_text().replace('in-\ntegrity','integrity').replace('method-\nologies','methodologies')
sections={}
heads=['SUMMARY','SKILLS','EXPERIENCE','PROJECTS','CERTIFICATIONS','EDUCATION','ACHIEVEMENTS']
for i,h in enumerate(heads): sections[h]=t.split(h+'\n',1)[1].split('\n'+heads[i+1]+'\n')[0] if i+1<len(heads) else t.split(h+'\n',1)[1]
def flat(x):return ' '.join(x.split())
projects=[]
for block in re.split(r'\n(?=[A-Z][^\n]+\([^\n]+\)\n)',sections['PROJECTS']):
 parts=block.split('\u2022');title=flat(parts[0]);cat=title.rsplit('(',1)[-1].rstrip(')');name=title.rsplit(' (',1)[0];projects.append({'title':name,'category':cat,'bullets':[flat(b) for b in parts[1:]],'slug':re.sub('[^a-z0-9]+','-',name.lower()).strip('-')})
(p/'notes/content.json').write_text(json.dumps({'sections':sections,'projects':projects},indent=2))
for d in ['assets/css','assets/js','assets/images','projects']: (p/d).mkdir(parents=True,exist_ok=True)
shutil.copyfile('/home/swati/extraction_output/cv.pdf',p/'assets/cv.pdf')
e=html.escape
navitems=['About','Experience','Projects','Skills','Education','Contact']
def nav(prefix=''):
 return '<a class="skip" href="#main">Skip to content</a><header><a class="brand" href="'+prefix+'index.html"><span class="mark">S.</span> Swati<span>Sisodia</span></a><button class="menu" aria-expanded="false" aria-controls="navigation">Menu</button><nav id="navigation">'+''.join('<a href="'+prefix+'index.html#'+x.lower()+'">'+x+'</a>' for x in navitems)+'</nav><a class="nav-cv" href="'+prefix+'assets/cv.pdf" download>Download CV ↗</a></header>'
def shell(title,body,prefix=''):
 return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Swati Sisodia ↗ cybersecurity, digital privacy, information security and governance. Portfolio, experience and projects from her CV."><meta name="theme-color" content="#f3ede4"><title>'+e(title)+' | Swati Sisodia</title><link rel="icon" href="data:,"><link rel="stylesheet" href="'+prefix+'assets/css/style.css"><script defer src="'+prefix+'assets/js/main.js"></script></head><body>'+nav(prefix)+body+'<footer><a class="brand" href="'+prefix+'index.html">Swati Sisodia<span> ↗ </span></a><span>Gandhinagar, Gujarat, India</span><a href="mailto:swatisisodia127@gmail.com">Get in touch ↗</a></footer></body></html>'
def title(k,n,desc=''):return '<div class="section-head"><div><p class="eyebrow">'+k+'</p><h2>'+n+'</h2></div>'+('<p>'+desc+'</p>' if desc else '')+'</div>'
def bullets(items):return '<ul>'+''.join('<li>'+e(b)+'</li>' for b in items)+'</ul>'
def card(pr,i,prefix=''):
 return '<article class="project card" data-category="'+e(pr['category'])+'"><div class="card-top"><span class="number">0'+str(i+1)+'</span><span class="pill">'+e(pr['category'])+'</span></div><h3><a href="'+prefix+'projects/'+pr['slug']+'.html">'+e(pr['title'])+'</a></h3><p>'+e(pr['bullets'][0])+'</p><a class="text-link" href="'+prefix+'projects/'+pr['slug']+'.html">Explore project <span aria-hidden="true">↗</span></a></article>'
summary=flat(sections['SUMMARY'])
body='<main id="main"><section class="hero wrap"><div><p class="eyebrow">Digital Trust and Privacy</p><h1>Swati<br><span>Sisodia.</span></h1><p class="role">Cybersecurity intern</p><p class="intro">'+e(summary.split('. ')[0]+'.')+'</p><div class="actions"><a class="button" href="#projects">View Projects ↗</a><a class="button secondary" href="assets/cv.pdf" download>Download CV ↗</a></div></div><aside class="focus card"><div class="card-top"><span class="eyebrow">Security &amp; governance</span><span class="pill">Portfolio</span></div><div class="focus-inner"><div class="orbit" aria-hidden="true"><span>SS</span></div><h2>Digital Trust<br>and Privacy</h2><p>Data Protection and Compliance</p><div class="focus-row"><span>Privacy Governance</span><span>↗</span></div><div class="focus-row"><span>Enterprise/Customer Identity</span><span>↗</span></div><div class="focus-row"><span>Gandhinagar, Gujarat, India</span><span>↗</span></div></div></aside></section>'
body+='<section id="about" class="wrap about">'+title('01 / About','A focus on digital trust.')+'<p class="large-copy">'+e(summary)+'</p></section>'
body+='<section id="experience" class="tinted"><div class="wrap">'+title('02 / Experience','Learning. Investigating. Protecting.')+'<div class="experience-list">'
for org,date,role,desc in [('Center Of Excellence, NFSU Gandhinagar','06/2026 – Present','Cybersecurity intern',sections['EXPERIENCE'].split('\u2022')[1].split('CTF Player')[0]),('CTF Player, Try hack me','05/2026 - Present','Remote',sections['EXPERIENCE'].split('\u2022')[2])]:
 body+='<article class="experience card"><div><p class="eyebrow">'+date+'</p><h3>'+org+'</h3><p>'+role+'</p></div><p>'+e(flat(desc))+'</p></article>'
body+='</div></div></section><section id="projects" class="wrap">'+title('03 / Projects','Security, put into practice.','Privacy governance, cloud security, and data protection.')+'<div class="filters" role="group" aria-label="Filter projects"><button class="selected" data-filter="all" aria-pressed="true">All projects</button>'+''.join('<button data-filter="'+e(pr['category'])+'" aria-pressed="false">'+e(pr['category'])+'</button>' for pr in projects)+'</div><div class="project-grid">'+''.join(card(pr,i) for i,pr in enumerate(projects))+'</div></section>'
body+='<section id="skills" class="tinted"><div class="wrap">'+title('04 / Skills','A multidisciplinary toolkit.')+'<h3 class="group-title">Technical</h3><div class="skills-grid">'
for b in sections['SKILLS'].split('Non-Technical:')[0].split('\u2022')[1:]:
 k,v=flat(b).split(':',1);body+='<article class="skill card"><h3>'+e(k)+'</h3><p>'+e(v.strip())+'</p></article>'
body+='</div><div class="soft-skill"><h3>Non-Technical</h3><p>'+e(flat(sections['SKILLS'].split('Non-Technical:')[1]).lstrip('\u2022 '))+'</p></div></div></section>'
body+='<section id="education" class="wrap">'+title('05 / Education','Foundations & credentials.')+'<div class="education-grid"><div><h3 class="group-title">Education</h3>'
for name,date,degree,description in [('National Forensic Sciences University (NFSU), Gandhinagar','2025 – Present','M.Sc. Digital Forensics and Information Security (CGPA: 8.4)','Participated in cybersecurity workshops, CTF competitions, and guest lectures on AI and information security.'),('Dr. C.V. Raman University, Kargi Road, Kota, Bilaspur','2023 – 2025','M.Sc. Mathematics','')]:
 body+='<article class="education card"><p class="eyebrow">'+date+'</p><h3>'+degree+'</h3><p>'+name+'</p><p>'+description+'</p></article>'
body+='</div><div><h3 class="group-title">Certifications</h3><div class="certs card">'+''.join('<p><span aria-hidden="true">↗</span> '+e(flat(c))+'</p>' for c in sections['CERTIFICATIONS'].split('|'))+'</div></div></div><div class="achievements">'+title('Recognition','Achievements')+bullets([flat(b) for b in sections['ACHIEVEMENTS'].split('\u2022')[1:]])+'</div></section>'
body+='<section id="contact" class="contact"><div class="wrap"><p class="eyebrow">06 / Contact</p><h2>Get in touch.</h2><p>Gandhinagar, Gujarat, India</p><a class="email" href="mailto:swatisisodia127@gmail.com">swatisisodia127@gmail.com ↗</a><div class="actions"><a class="button" href="https://www.linkedin.com/in/swati-sisodia-5890741a0/">LinkedIn ↗</a><a class="button secondary" href="https://github.com/swatisisodia">GitHub ↗</a><a class="button secondary" href="assets/cv.pdf" download>Download CV ↗</a></div></div></section></main>'
(p/'index.html').write_text(shell('Portfolio',body))
for i,pr in enumerate(projects):
 b='<main id="main" class="wrap detail"><a class="text-link" href="../index.html#projects">↗ All projects</a><p class="eyebrow">Project / 0'+str(i+1)+'</p><h1>'+e(pr['title'])+'</h1><div class="metadata"><span>Swati Sisodia</span><span>'+e(pr['category'])+'</span></div><div class="article-layout"><article class="article card"><h2>Project overview</h2>'+bullets(pr['bullets'])+'</article><aside class="card detail-aside"><p class="eyebrow">Project area</p><h3>'+e(pr['category'])+'</h3><a class="text-link" href="../assets/cv.pdf" download>Download CV ↗</a></aside></div><section class="related">'+title('Keep exploring','Related projects')+'<div class="project-grid">'+''.join(card(projects[j],j,'../') for j in [(i+1)%len(projects),(i+2)%len(projects)])+'</div></section></main>'
 (p/('projects/'+pr['slug']+'.html')).write_text(shell(pr['title'],b,'../'))
print('Built',len(projects),'project pages')
