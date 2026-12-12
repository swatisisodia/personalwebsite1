# Swati Sisodia — personal portfolio

Static HTML, CSS and vanilla JavaScript; no external assets, tracking, backend or build dependencies. Content comes exclusively from the supplied CV. Screenshots and local blog HTML informed design and page structure only.

## Structure
- index.html: hero, about, experience, projects, skills, education, certifications, achievements and contact.
- projects/*.html: five project detail pages.
- assets/css/style.css, assets/js/main.js: responsive styling and interactions.
- assets/cv.pdf: unchanged original CV.
- assets/images/: reserved, intentionally empty (no CV photo supplied).
- notes/: original CV text, design/structure specifications, content data and test evidence.
- build.py: generates HTML from notes/cv-content.txt. Run `python3 build.py` in Ubuntu; generator root is /home/swati/site.
- validate.py and browser_test.py: verification scripts.

## Run in Ubuntu VM
`python3 -m http.server 8080 --bind 0.0.0.0 --directory /home/swati/site`

The running server was started with nohup and logs to server.log. To expose it to Windows, keep this command running in a Windows terminal:
`ssh -N -L 8080:127.0.0.1:8080 -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 swati@192.168.130.128`

Then open http://localhost:8080. The current tunnel runs in a hidden Windows process. Both VM and SSH connection must remain available. No public deployment or startup service is configured.

The requested Windows site folder is a complete copy of the VM source. To serve that copy directly instead, stop the SSH tunnel and run `python -m http.server 8080 --directory "C:\Users\swati\Desktop\Personal Website\site"`.

## Content decisions
No portrait, phone, languages, project dates, repository links or testimonials were supplied; none are invented. The LinkedIn label uses the PDF's actual embedded destination, which differs from its displayed shorthand. CV line-wrap hyphenation is joined for readable text. Roles, dates, institutions, project descriptions and certifications retain the CV wording. Contact uses mailto and profile links without a form backend.
