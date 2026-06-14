# -*- coding: utf-8 -*-
"""Generate a premium services.html by splicing a new <main> into the standard shell."""
shell = open('fleet.html', encoding='utf-8').read()
head = shell[:shell.index('</header>') + len('</header>')]
tail = shell[shell.index('<!-- Footer -->'):]

HW = "https://images.unsplash.com/photo-1469854523086-cc02fe5d8800?auto=format&fit=crop&w=1800&q=80"

tiers = [
 ("local_taxi","Local City Taxi","Point-to-point city rides, hourly rentals and sightseeing with professional chauffeurs who know every lane.","fleet.html"),
 ("flight_takeoff","Airport &amp; Railway","Guaranteed on-time pickups and drops with flight tracking, meet-and-greet and zero waiting charges.","contact.html"),
 ("distance","Outstation Journeys","One-way and round trips across state lines &mdash; weekend getaways, business travel and inter-city runs.","destinations.html"),
 ("temple_hindu","Pilgrimage Tours","Curated Char Dham, Kashi, Ayodhya and Shakti-peeth circuits with senior-friendly, comfortable vehicles.","destinations.html"),
 ("corporate_fare","Corporate Fleet","Managed employee transport and bulk car allotment (20&ndash;400+) for companies via our vendor network.","contact.html"),
 ("celebration","Weddings &amp; Events","Decorated luxury cars, guest shuttles and multi-vehicle logistics handled end-to-end for your big day.","contact.html"),
]
tier_cards = "".join(f'''<div class="group bg-surface-container-lowest rounded-3xl border border-outline-variant p-8 hover:border-secondary transition-colors ss-lift">
<div class="w-14 h-14 rounded-2xl bg-primary-fixed text-primary flex items-center justify-center mb-6 group-hover:bg-primary group-hover:text-white transition-colors"><span class="material-symbols-outlined">{ic}</span></div>
<h3 class="font-headline-sm text-headline-sm text-primary mb-3">{t}</h3>
<p class="text-on-surface-variant mb-6">{desc}</p>
<a href="{href}" class="text-secondary font-bold inline-flex items-center gap-1 group-hover:gap-2 transition-all">Enquire <span class="material-symbols-outlined text-[18px]">trending_flat</span></a>
</div>''' for ic, t, desc, href in tiers)

steps = [("1","Tell us your need","Share your route, dates and group size &mdash; by call, form or WhatsApp."),
         ("2","Get matched","We assign the right vehicle class and a background-verified chauffeur."),
         ("3","Travel worry-free","GPS-tracked, sanitised, insured rides with 24/7 support on call."),
         ("4","Pay transparently","Fixed fares, GST billing, no hidden charges &mdash; one clean invoice.")]
step_cards = "".join(f'''<div class="relative">
<div class="text-secondary/30 font-display-lg text-[64px] leading-none font-bold">{n}</div>
<h4 class="font-headline-sm text-headline-sm text-primary -mt-4 mb-2">{t}</h4>
<p class="text-on-surface-variant text-body-md">{d}</p></div>''' for n, t, d in steps)

main = f'''<main>
<section class="relative overflow-hidden bg-primary text-on-primary">
<img src="{HW}" alt="" class="absolute inset-0 w-full h-full object-cover opacity-20"/>
<div class="absolute inset-0 bg-gradient-to-r from-primary via-primary/90 to-primary/40"></div>
<div class="relative max-w-container-max mx-auto px-margin-desktop py-20 md:py-28">
<div class="flex items-center gap-3 mb-5"><span class="w-10 h-[1px] bg-secondary-fixed"></span><span class="font-label-lg text-label-lg text-secondary-fixed tracking-widest uppercase">What We Do</span></div>
<h1 class="font-display-lg text-display-lg md:text-[60px] md:leading-[66px] max-w-3xl">Professional Transport, <span class="italic font-normal text-secondary-fixed">Simplified</span></h1>
<p class="font-body-lg text-body-lg text-on-primary-container/90 max-w-2xl mt-6">One trusted partner for every mile &mdash; corporate mobility, pilgrimage tours, weddings, airport runs and daily commutes, delivered with institutional precision.</p>
<div class="flex flex-wrap gap-4 mt-10">
<a href="contact.html" class="inline-flex items-center gap-2 bg-secondary text-white font-label-lg text-label-lg px-8 py-4 rounded-full hover:bg-white hover:text-primary transition-colors">Reserve Now <span class="material-symbols-outlined">arrow_outward</span></a>
<a href="https://wa.me/919000012345" class="inline-flex items-center gap-2 border border-white/30 text-white font-label-lg text-label-lg px-8 py-4 rounded-full hover:bg-white/10 transition-colors"><span class="material-symbols-outlined">chat</span> WhatsApp Us</a>
</div></div></section>

<section class="py-section-gap px-margin-desktop bg-surface">
<div class="max-w-container-max mx-auto">
<div class="text-center max-w-2xl mx-auto mb-14">
<span class="font-label-lg text-label-lg text-secondary tracking-widest uppercase">Our Services</span>
<h2 class="font-headline-md text-headline-md text-primary mt-3 mb-3">Built Around Your Journey</h2>
<p class="text-on-surface-variant">Pick a service or combine several &mdash; the same standard of safety and punctuality applies to every ride.</p>
</div>
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">{tier_cards}</div>
</div></section>

<section class="py-section-gap px-margin-desktop bg-surface-container-low">
<div class="max-w-container-max mx-auto">
<div class="mb-14"><span class="font-label-lg text-label-lg text-secondary tracking-widest uppercase">How It Works</span>
<h2 class="font-headline-md text-headline-md text-primary mt-3">Booked in Four Simple Steps</h2></div>
<div class="grid grid-cols-1 md:grid-cols-4 gap-10">{step_cards}</div>
</div></section>

<section class="px-margin-desktop py-section-gap bg-surface">
<div class="max-w-container-max mx-auto bg-primary text-on-primary rounded-[40px] p-12 grid md:grid-cols-2 gap-10 items-center relative overflow-hidden">
<div class="absolute -bottom-16 -right-16 w-72 h-72 bg-secondary rounded-full opacity-10 blur-3xl"></div>
<div class="relative"><h2 class="font-headline-md text-headline-md mb-4">Corporate &amp; Bulk Contracts</h2>
<p class="text-on-primary-container">Managing employee transport or a large event? We allot 20 to 400+ vehicles through our verified vendor network &mdash; single invoice, GST billing, live tracking dashboard and SLA-backed availability.</p>
<ul class="mt-6 space-y-2">
<li class="flex items-center gap-3"><span class="material-symbols-outlined text-secondary-fixed">check_circle</span> Dedicated account manager</li>
<li class="flex items-center gap-3"><span class="material-symbols-outlined text-secondary-fixed">check_circle</span> Monthly MIS &amp; trip reports</li></ul></div>
<div class="relative flex md:justify-end"><a href="contact.html" class="inline-flex items-center gap-2 bg-secondary text-white font-label-lg text-label-lg px-8 py-4 rounded-full hover:bg-white hover:text-primary transition-colors">Talk to Corporate Desk <span class="material-symbols-outlined">arrow_outward</span></a></div>
</div></section>

<section class="px-margin-desktop pb-section-gap bg-surface">
<div class="max-w-container-max mx-auto grid md:grid-cols-2 gap-6">
<div class="rounded-[32px] border border-outline-variant bg-surface-container-lowest p-10 flex flex-col items-start ss-lift">
<div class="w-14 h-14 rounded-2xl bg-secondary-container text-on-secondary-container flex items-center justify-center mb-6"><span class="material-symbols-outlined">support_agent</span></div>
<h3 class="font-headline-sm text-headline-sm text-primary mb-2">Talk to a Travel Expert</h3>
<p class="text-on-surface-variant mb-6 flex-1">Not sure which service fits? Our team will plan the route, vehicle and budget with you in minutes.</p>
<a href="contact.html" class="inline-flex items-center gap-2 bg-primary text-white font-label-lg text-label-lg px-7 py-3.5 rounded-full hover:bg-secondary transition-colors">Speak to an Expert <span class="material-symbols-outlined text-[18px]">arrow_outward</span></a>
</div>
<div class="rounded-[32px] bg-primary text-on-primary p-10 flex flex-col items-start relative overflow-hidden ss-lift">
<div class="absolute -top-12 -right-12 w-48 h-48 bg-secondary rounded-full opacity-15 blur-3xl"></div>
<div class="relative w-14 h-14 rounded-2xl bg-secondary text-white flex items-center justify-center mb-6"><span class="material-symbols-outlined">chat</span></div>
<h3 class="relative font-headline-sm text-headline-sm mb-2">Quick Chat on WhatsApp</h3>
<p class="relative text-on-primary-container mb-6 flex-1">Prefer to type? Send us your trip details and get a fixed quote back within 30 minutes.</p>
<a href="https://wa.me/919000012345" class="relative inline-flex items-center gap-2 bg-white text-primary font-label-lg text-label-lg px-7 py-3.5 rounded-full hover:bg-secondary hover:text-white transition-colors"><span class="material-symbols-outlined text-[18px]">chat</span> Message Us</a>
</div>
</div></section>
</main>'''

open('services.html', 'w', encoding='utf-8').write(head + "\n" + main + "\n" + tail)
print("services.html rebuilt premium; size", len(head + main + tail))
