# -*- coding: utf-8 -*-
"""Standardize the navbar + <title> across every page. Run AFTER _build.py."""
import re, glob

MENU = [("Home","index.html"),("About Us","about.html"),("Fleet","fleet.html"),
        ("Destinations","destinations.html"),("Services","services.html"),("Contact","contact.html")]
TITLES = {
 "index.html":"Shiv Shakti Tours &amp; Travels | Corporate &amp; Personal Cab Service",
 "about.html":"About Us | Shiv Shakti Tours &amp; Travels",
 "fleet.html":"Our Fleet | Shiv Shakti Tours &amp; Travels",
 "destinations.html":"Destinations | Shiv Shakti Tours &amp; Travels",
 "services.html":"Services &amp; Tour Packages | Shiv Shakti Tours &amp; Travels",
 "contact.html":"Contact Us | Shiv Shakti Tours &amp; Travels",
 "reviews.html":"Customer Reviews | Shiv Shakti Tours &amp; Travels",
}
ACT="font-label-lg text-label-lg text-primary font-bold border-b-2 border-secondary pb-1"
INA="font-label-lg text-label-lg text-on-surface-variant hover:text-secondary transition-colors duration-200"
MACT="block py-2.5 px-3 rounded-lg bg-secondary-container text-on-secondary-container font-bold"
MINA="block py-2.5 px-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors"

def header(active):
    desk="".join(f'<li><a class="{ACT if h==active else INA}" href="{h}">{n}</a></li>' for n,h in MENU)
    mob ="".join(f'<li><a class="{MACT if h==active else MINA}" href="{h}">{n}</a></li>' for n,h in MENU)
    return f'''<!-- Header / Navigation -->
<header class="sticky top-0 z-50 bg-surface border-b border-outline-variant">
<nav class="flex justify-between items-center w-full px-margin-desktop py-4 max-w-container-max mx-auto">
<a href="index.html" class="flex items-center gap-2">
<div class="bg-primary p-2 rounded-lg"><span class="material-symbols-outlined text-on-primary">local_taxi</span></div>
<div class="font-display-lg text-headline-sm font-bold text-primary">Shiv Shakti <span class="text-secondary">Travels</span></div>
</a>
<ul class="hidden md:flex items-center gap-8">{desk}</ul>
<div class="flex items-center gap-3">
<div class="hidden lg:flex flex-col items-end">
<span class="font-label-sm text-[10px] text-on-surface-variant uppercase tracking-widest">Talk to a Planner</span>
<span class="font-bold text-primary">+91 90000 12345</span></div>
<a href="contact.html" class="hidden sm:inline-block bg-secondary-container text-on-secondary-container font-label-lg text-label-lg px-6 py-3 rounded-full hover:scale-95 transition-transform duration-200 shadow-sm">Book a Cab</a>
<button id="ss-menu-btn" aria-label="Open menu" class="md:hidden w-10 h-10 flex items-center justify-center rounded-lg text-primary hover:bg-surface-container"><span class="material-symbols-outlined">menu</span></button>
</div>
</nav>
<div id="ss-mobile-menu" class="md:hidden hidden border-t border-outline-variant bg-surface px-margin-mobile py-3">
<ul class="flex flex-col gap-1">{mob}</ul>
</div>
</header>'''

hdr_re=re.compile(r'<!-- Header / Navigation -->.*?</header>', re.S)
hdr_re2=re.compile(r'<header\b.*?</header>', re.S)
# some legacy pages (e.g. contact) use a bare top <nav> with no <header> wrapper
nav_re=re.compile(r'(?:<!-- Top Navigation -->\s*)?<nav\b[^>]*sticky[^>]*>.*?</nav>', re.S)
n=0
for f in glob.glob('*.html'):
    h=open(f,encoding='utf-8').read()
    active="destinations.html" if f.startswith('d-') else f
    new=header(active)
    if hdr_re.search(h):   h2=hdr_re.sub(lambda m:new,h,count=1)
    elif hdr_re2.search(h): h2=hdr_re2.sub(lambda m:new,h,count=1)
    else:                  h2=nav_re.sub(lambda m:new,h,count=1)
    if f in TITLES:
        h2=re.sub(r'<title>.*?</title>','<title>%s</title>'%TITLES[f],h2,count=1,flags=re.S)
    if h2!=h:
        open(f,'w',encoding='utf-8').write(h2); n+=1
print("navfix applied to",n,"pages")
