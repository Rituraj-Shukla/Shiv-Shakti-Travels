# -*- coding: utf-8 -*-
"""Post-processor: standardize navbar + footer + <title> and inject the splash
on EVERY page. Run after _build.py."""
import re, glob

MENU = [("Home","index.html"),("About Us","about.html"),("Fleet","fleet.html"),
        ("Destinations","destinations.html"),("Services","services.html"),("Contact","contact.html")]
TITLES = {
 "index.html":"Shiv Shakti Tours &amp; Travels | Premium Corporate &amp; Personal Travel",
 "about.html":"About Us | Shiv Shakti Tours &amp; Travels",
 "fleet.html":"Our Fleet | Shiv Shakti Tours &amp; Travels",
 "destinations.html":"Destinations | Shiv Shakti Tours &amp; Travels",
 "services.html":"Services &amp; Tour Packages | Shiv Shakti Tours &amp; Travels",
 "contact.html":"Contact Us | Shiv Shakti Tours &amp; Travels",
 "reviews.html":"Guest Stories | Shiv Shakti Tours &amp; Travels",
}
ACT="font-label-lg text-label-lg text-primary font-bold border-b-2 border-secondary pb-1"
INA="font-label-lg text-label-lg text-on-surface-variant hover:text-secondary transition-colors duration-200"
MACT="block py-2.5 px-3 rounded-lg bg-secondary-container text-on-secondary-container font-bold"
MINA="block py-2.5 px-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors"

def header(active):
    desk="".join(f'<li><a class="{ACT if h==active else INA}" href="{h}">{n}</a></li>' for n,h in MENU)
    mob ="".join(f'<li><a class="{MACT if h==active else MINA}" href="{h}">{n}</a></li>' for n,h in MENU)
    return f'''<!-- Header / Navigation -->
<header class="sticky top-0 z-50 bg-surface/90 backdrop-blur-md border-b border-outline-variant">
<nav class="flex justify-between items-center w-full px-margin-desktop py-4 max-w-container-max mx-auto">
<a href="index.html" class="flex items-center gap-2.5 group">
<div class="bg-primary p-2 rounded-lg group-hover:bg-secondary transition-colors"><span class="material-symbols-outlined text-on-primary">local_taxi</span></div>
<div class="font-display-lg text-headline-sm font-bold text-primary leading-none">Shiv Shakti <span class="text-secondary">Travels</span><span class="block font-label-sm text-[9px] tracking-[0.3em] text-on-surface-variant uppercase mt-0.5">Tours &amp; Travels</span></div>
</a>
<ul class="hidden md:flex items-center gap-8">{desk}</ul>
<div class="flex items-center gap-3">
<a href="contact.html" class="group hidden sm:inline-flex items-center gap-2 bg-primary text-white font-label-lg text-label-lg pl-6 pr-5 py-3 rounded-full hover:bg-secondary transition-colors shadow-sm">Reserve Now <span class="material-symbols-outlined text-[18px] group-hover:translate-x-0.5 transition-transform">arrow_outward</span></a>
<button id="ss-menu-btn" aria-label="Open menu" class="md:hidden w-10 h-10 flex items-center justify-center rounded-lg text-primary hover:bg-surface-container"><span class="material-symbols-outlined">menu</span></button>
</div>
</nav>
<div id="ss-mobile-menu" class="md:hidden hidden border-t border-outline-variant bg-surface px-margin-mobile py-3">
<ul class="flex flex-col gap-1">{mob}</ul>
</div>
</header>'''

JOURNEYS = [("Corporate Employee Transport","services.html"),("Event Logistics","services.html"),
            ("Outstation Roundtrips","destinations.html"),("Airport Meet &amp; Greet","services.html"),
            ("Cab &amp; Driver Hire","fleet.html")]
EXPLORE = [("Home","index.html"),("About Us","about.html"),("Our Fleet","fleet.html"),
           ("Destinations","destinations.html"),("Contact Us","contact.html")]

def footer():
    exp="".join(f'<li><a class="hover:text-white transition-opacity duration-200" href="{h}">{n}</a></li>' for n,h in EXPLORE)
    jou="".join(f'<li><a class="hover:text-white transition-opacity duration-200 inline-flex items-center gap-1 group" href="{h}">{n}<span class="material-symbols-outlined text-[14px] opacity-0 group-hover:opacity-100 -translate-x-1 group-hover:translate-x-0 transition-all">arrow_forward</span></a></li>' for n,h in JOURNEYS)
    return f'''<!-- Footer -->
<footer class="bg-primary text-on-primary">
<div class="grid grid-cols-1 md:grid-cols-4 gap-gutter px-margin-desktop py-section-gap max-w-container-max mx-auto">
<div>
<a href="index.html" class="flex items-center gap-2 mb-8">
<div class="bg-secondary-container p-1 rounded-lg"><span class="material-symbols-outlined text-on-secondary-container text-[20px]">local_taxi</span></div>
<div class="font-display-lg text-headline-sm font-bold text-secondary-fixed">Shiv Shakti</div></a>
<p class="text-surface-variant font-body-md text-body-md mb-8">Premium transportation crafted with devotion &mdash; serving corporates and families with absolute comfort and punctuality since 2008.</p>
<div class="flex gap-4">
<a aria-label="WhatsApp" class="w-10 h-10 rounded-full border border-outline-variant flex items-center justify-center hover:bg-white/10 transition-colors" href="https://wa.me/919000012345"><span class="material-symbols-outlined text-[20px]">chat</span></a>
<a aria-label="Instagram" class="w-10 h-10 rounded-full border border-outline-variant flex items-center justify-center hover:bg-white/10 transition-colors" href="#"><span class="material-symbols-outlined text-[20px]">photo_camera</span></a>
<a aria-label="Community" class="w-10 h-10 rounded-full border border-outline-variant flex items-center justify-center hover:bg-white/10 transition-colors" href="#"><span class="material-symbols-outlined text-[20px]">group</span></a>
</div>
</div>
<div><h4 class="font-bold text-lg mb-8">Explore</h4>
<ul class="space-y-4 text-surface-variant font-label-sm text-label-sm">{exp}</ul></div>
<div><h4 class="font-bold text-lg mb-8">Journeys</h4>
<ul class="space-y-4 text-surface-variant font-label-sm text-label-sm">{jou}</ul></div>
<div><h4 class="font-bold text-lg mb-8">Reach us</h4>
<ul class="space-y-6 text-surface-variant font-label-sm text-label-sm">
<li class="flex gap-4"><span class="material-symbols-outlined text-secondary-fixed">location_on</span><span>12, Trimurti Plaza, Lake View Road,<br/>Haridwar, Uttarakhand 249401</span></li>
<li class="flex gap-4"><span class="material-symbols-outlined text-secondary-fixed">call</span><span>+91 90000 12345</span></li>
<li class="flex gap-4"><span class="material-symbols-outlined text-secondary-fixed">mail</span><span>yatra@shivshaktitoursandtravels.com</span></li>
</ul>
<div class="mt-8 flex gap-2">
<input aria-label="Email for offers" class="bg-white/10 border-none rounded-lg px-4 py-2 w-full text-sm outline-none focus:ring-1 focus:ring-secondary" placeholder="Email for offers" type="email"/>
<button class="bg-secondary text-white w-10 h-10 rounded-lg flex items-center justify-center shrink-0 hover:bg-secondary-fixed-dim transition-colors"><span class="material-symbols-outlined">arrow_forward</span></button>
</div></div>
</div>
<div class="border-t border-white/10 px-margin-desktop py-8 max-w-container-max mx-auto flex flex-col md:flex-row justify-between items-center gap-4 text-surface-variant text-label-sm">
<p>&copy; 2026 Shiv Shakti Tours &amp; Travels. All rights reserved.</p>
<p class="flex items-center gap-2 italic">Crafted with devotion in Haridwar, Bharat <span class="material-symbols-outlined text-secondary-fixed text-[16px]">spa</span></p>
</div>
</footer>'''

hdr_re=re.compile(r'<!-- Header / Navigation -->.*?</header>', re.S)
hdr_re2=re.compile(r'<header\b.*?</header>', re.S)
nav_re=re.compile(r'(?:<!-- Top Navigation -->\s*)?<nav\b[^>]*sticky[^>]*>.*?</nav>', re.S)
ftr_re=re.compile(r'(?:<!-- Footer -->\s*)?<footer\b.*?</footer>', re.S)

n=0
for f in glob.glob('*.html'):
    h=open(f,encoding='utf-8').read(); orig=h
    active="destinations.html" if f.startswith('d-') else f
    # header
    new=header(active)
    if hdr_re.search(h):    h=hdr_re.sub(lambda m:new,h,count=1)
    elif hdr_re2.search(h): h=hdr_re2.sub(lambda m:new,h,count=1)
    else:                   h=nav_re.sub(lambda m:new,h,count=1)
    # footer
    if ftr_re.search(h):    h=ftr_re.sub(lambda m:footer(),h,count=1)
    # title
    if f in TITLES:         h=re.sub(r'<title>.*?</title>','<title>%s</title>'%TITLES[f],h,count=1,flags=re.S)
    # splash on every page
    if 'assets/splash.css' not in h: h=h.replace('</head>','<link rel="stylesheet" href="assets/splash.css"/>\n</head>',1)
    if 'assets/splash.js'  not in h: h=h.replace('</body>','<script src="assets/splash.js"></script>\n</body>',1)
    if h!=orig: open(f,'w',encoding='utf-8').write(h); n+=1
print("navfix (header+footer+splash+title) applied to",n,"pages")
