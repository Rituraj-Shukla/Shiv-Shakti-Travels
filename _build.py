# -*- coding: utf-8 -*-
"""Build-time generator for Shiv Shakti Travels.
Resolves REAL photos (Wikipedia pageimages API) for destinations + cars, caches them,
and generates: destinations.html, d-<slug>.html (one per destination), fleet.html.
Output is pure static HTML (no runtime API calls)."""
import json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, "_imgcache.json")

# ---- Unsplash fallbacks (verified live) by category ----
FB = {
    "temple":  "https://images.unsplash.com/photo-1582510003544-4d00b7f74220?auto=format&fit=crop&w=1200&q=80",
    "ghat":    "https://images.unsplash.com/photo-1561361513-2d000a50f0dc?auto=format&fit=crop&w=1200&q=80",
    "taj":     "https://images.unsplash.com/photo-1564507592333-c60657eea523?auto=format&fit=crop&w=1200&q=80",
    "lake":    "https://images.unsplash.com/photo-1605649487212-47bdab064df7?auto=format&fit=crop&w=1200&q=80",
    "fort":    "https://images.unsplash.com/photo-1524492412937-b28074a5d7da?auto=format&fit=crop&w=1200&q=80",
    "car":     "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=1200&q=80",
    "suv":     "https://images.unsplash.com/photo-1606664515524-ed2f786a0bd6?auto=format&fit=crop&w=1200&q=80",
    "van":     "https://images.unsplash.com/photo-1609920658906-8223bd289001?auto=format&fit=crop&w=1200&q=80",
    "luxury":  "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=1200&q=80",
}

try:
    _cache = {k: v for k, v in json.load(open(CACHE, encoding="utf-8")).items() if v}
except Exception:
    _cache = {}

def wiki_img(title, size=1000):
    """Return a real lead-image URL for a Wikipedia topic, or None."""
    key = title + "|" + str(size)
    if key in _cache:
        return _cache[key]
    url = ("https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageimages"
           "&piprop=thumbnail&pithumbsize=%d&redirects=1&titles=%s"
           % (size, urllib.parse.quote(title)))
    out = None
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ShivShaktiBuild/1.0 (contact@shivshaktitoursandtravels.com)"})
            d = json.load(urllib.request.urlopen(req, timeout=20))
            p = list(d["query"]["pages"].values())[0]
            out = p.get("thumbnail", {}).get("source")
            break
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(2 + attempt * 2); continue
            sys.stderr.write("WARN wiki %s: %s\n" % (title, e)); break
        except Exception as e:
            sys.stderr.write("WARN wiki %s: %s\n" % (title, e)); break
    time.sleep(1.0)  # be polite
    if out:                       # only cache successes so misses retry next run
        _cache[key] = out
        json.dump(_cache, open(CACHE, "w", encoding="utf-8"))
    return out

def img(title, fb):
    return wiki_img(title) or FB[fb]

def hi_res(url, w=1600):
    """Bump a Wikimedia thumbnail to a larger width for a crisp hero."""
    if not url:
        return url
    m = re.search(r'/(\d{2,4})px-', url)
    if m and int(m.group(1)) < w:
        return url.replace(m.group(0), "/%dpx-" % w)
    if "images.unsplash.com" in url:
        return re.sub(r'w=\d+', "w=1600", url)
    return url

# =====================================================================
# DATA — DESTINATIONS (16). hero + 3 gallery titles each.
# =====================================================================
DEST = [
 dict(slug="varanasi", name="Varanasi", region="Uttar Pradesh", fb="ghat",
   tagline="Where time flows into eternity",
   hero="Kashi Vishwanath Temple", gal=["Dashashwamedh Ghat","Ganges in Hinduism","Sarnath"],
   dist="From Haridwar · 905 km", drive="14–15 hrs", best="Oct – Mar", car="Innova Crysta / Tempo",
   about=["Varanasi — Kashi, the city of light — is among the oldest continually inhabited cities on Earth. Pilgrims gather along the ghats of the Ganga at dawn for a darshan that has not changed in millennia.",
          "Our chauffeurs know every lane to the Kashi Vishwanath corridor, the best vantage for the evening Ganga Aarti at Dashashwamedh, and the quiet route to Sarnath where the Buddha gave his first sermon."]),
 dict(slug="ayodhya", name="Ayodhya", region="Uttar Pradesh", fb="temple",
   tagline="The birthplace of Lord Ram",
   hero="Ram Mandir", gal=["Hanuman Garhi","Saryu","Ayodhya"],
   dist="From Haridwar · 640 km", drive="11–12 hrs", best="Oct – Mar", car="Dzire / Ertiga",
   about=["Ayodhya, on the banks of the Saryu, is reborn as one of India's most visited pilgrimage towns since the consecration of the grand Ram Mandir.",
          "We arrange comfortable darshan trips with priority pickups, senior-friendly seating and pre-booked parking near the temple complex."]),
 dict(slug="agra", name="Agra", region="Uttar Pradesh", fb="taj",
   tagline="A monument to eternal love",
   hero="Taj Mahal", gal=["Agra Fort","Fatehpur Sikri","Mehtab Bagh"],
   dist="From Haridwar · 380 km", drive="6–7 hrs", best="Oct – Mar", car="Dzire / Innova",
   about=["The Taj Mahal at sunrise is reason enough for the journey, but Agra rewards the curious with the red-sandstone Agra Fort and the ghost-city of Fatehpur Sikri.",
          "A popular one-day corporate day-trip — we time the drive so guests reach the East Gate before the morning crowds."]),
 dict(slug="haridwar", name="Haridwar", region="Uttarakhand", fb="ghat",
   tagline="The gateway to the gods",
   hero="Har Ki Pauri", gal=["Ganga Aarti","Mansa Devi Temple","Chandi Devi Temple"],
   dist="Our home city", drive="Local", best="All year", car="Any class",
   about=["Haridwar, where the Ganga leaves the mountains for the plains, is our home. The evening aarti at Har Ki Pauri, with thousands of diyas on the water, is unforgettable.",
          "As locals we offer the widest choice here — hourly rentals, temple circuits to Mansa Devi and Chandi Devi, and onward transfers to Rishikesh and the Char Dham."]),
 dict(slug="rishikesh", name="Rishikesh", region="Uttarakhand", fb="ghat",
   tagline="Yoga capital of the world",
   hero="Lakshman Jhula", gal=["Triveni Ghat","Neelkanth Mahadev Temple","Rishikesh"],
   dist="From Haridwar · 25 km", drive="45 min", best="Sep – Jun", car="Swift / Dzire",
   about=["Rishikesh balances the spiritual and the adventurous — riverside ashrams and the Ganga Aarti at Triveni Ghat on one side, white-water rafting and the iconic suspension bridges on the other.",
          "A favourite short getaway from Haridwar; ask about our half-day and full-day Rishikesh packages."]),
 dict(slug="mathura", name="Mathura", region="Uttar Pradesh", fb="temple",
   tagline="The land where Krishna was born",
   hero="Krishna Janmasthan Temple Complex", gal=["Vishram Ghat","Mathura","Dwarkadhish Temple, Mathura"],
   dist="From Haridwar · 360 km", drive="6–7 hrs", best="Oct – Mar (Holi!)", car="Dzire / Ertiga",
   about=["Mathura, the birthplace of Lord Krishna, comes alive at the Janmasthan complex and along the Yamuna at Vishram Ghat.",
          "Pair it with neighbouring Vrindavan for a complete Braj-bhoomi pilgrimage — we run this as a popular two-town circuit."]),
 dict(slug="vrindavan", name="Vrindavan", region="Uttar Pradesh", fb="temple",
   tagline="The playground of Krishna",
   hero="Banke Bihari Temple", gal=["Prem Mandir","ISKCON Vrindavan","Vrindavan"],
   dist="From Haridwar · 370 km", drive="6–7 hrs", best="Oct – Mar", car="Dzire / Ertiga",
   about=["Vrindavan's thousand temples range from the intimate Banke Bihari to the marble grandeur of Prem Mandir, lit each evening in changing colours.",
          "Our drivers navigate the narrow temple lanes and arrange wheelchair-friendly drop points for elderly devotees."]),
 dict(slug="amritsar", name="Amritsar", region="Punjab", fb="temple",
   tagline="Home of the Golden Temple",
   hero="Golden Temple", gal=["Jallianwala Bagh","Wagah border ceremony","Amritsar"],
   dist="From Haridwar · 480 km", drive="8–9 hrs", best="Oct – Mar", car="Innova / XUV700",
   about=["The Harmandir Sahib — the Golden Temple — floating on its sacred sarovar is one of the most moving sights in India, open to all and serving the world's largest free kitchen.",
          "We also cover the solemn Jallianwala Bagh and the high-energy Wagah border retreat ceremony at sunset."]),
 dict(slug="ujjain", name="Ujjain", region="Madhya Pradesh", fb="temple",
   tagline="Abode of Mahakaleshwar",
   hero="Mahakaleshwar Jyotirlinga", gal=["Ram Ghat, Ujjain","Kal Bhairav Temple","Ujjain"],
   dist="From Haridwar · 920 km", drive="15–16 hrs", best="Oct – Mar", car="Innova / Tempo",
   about=["Ujjain on the Shipra is one of the seven sacred Sapta Puri and host of the Simhastha Kumbh. The Bhasma Aarti at Mahakaleshwar before dawn is a once-in-a-lifetime darshan.",
          "For long-haul pilgrimages like this we recommend our diesel SUVs and tempo travellers with two drivers."]),
 dict(slug="kedarnath", name="Kedarnath", region="Uttarakhand", fb="temple",
   tagline="The highest Jyotirlinga",
   hero="Kedarnath Temple", gal=["Kedarnath","Mandakini River","Gaurikund"],
   dist="From Haridwar · 240 km + trek", drive="9–10 hrs to Gaurikund", best="May – Jun, Sep – Oct", car="Scorpio / Innova",
   about=["Kedarnath, set against the Himalayan snows at 3,583 m, is the most remote of the Char Dham. The road ends at Gaurikund; the final stretch is a 16 km trek, pony or helicopter.",
          "We specialise in Char Dham logistics — sturdy hill-tested SUVs, experienced mountain drivers and flexible multi-day itineraries."]),
 dict(slug="badrinath", name="Badrinath", region="Uttarakhand", fb="temple",
   tagline="Sacred seat of Lord Vishnu",
   hero="Badrinath Temple", gal=["Mana, Uttarakhand","Alaknanda River","Badrinath"],
   dist="From Haridwar · 315 km", drive="10–11 hrs", best="May – Oct", car="Scorpio / Innova",
   about=["Badrinath's brightly painted temple sits beside the Alaknanda below Neelkanth peak, with the last Indian village of Mana just beyond.",
          "Often combined with Kedarnath as the Do Dham yatra — our hill drivers handle the high passes with care."]),
 dict(slug="jaipur", name="Jaipur", region="Rajasthan", fb="fort",
   tagline="The royal pink city",
   hero="Hawa Mahal", gal=["Amer Fort","City Palace, Jaipur","Jal Mahal"],
   dist="From Haridwar · 530 km", drive="8–9 hrs", best="Oct – Mar", car="Dzire / Innova",
   about=["Jaipur's pink-washed old city, the honeycomb Hawa Mahal and the hilltop Amer Fort make it the jewel of Rajasthan's Golden Triangle.",
          "A favourite leisure and corporate-offsite destination; we offer multi-day Rajasthan tours with English-speaking driver-guides."]),
 dict(slug="pushkar", name="Pushkar", region="Rajasthan", fb="lake",
   tagline="Lake town of Lord Brahma",
   hero="Pushkar Lake", gal=["Brahma Temple, Pushkar","Pushkar","Pushkar Fair"],
   dist="From Haridwar · 670 km", drive="11–12 hrs", best="Oct – Mar", car="Dzire / Ertiga",
   about=["Pushkar wraps around a holy lake ringed by 52 ghats and is home to one of the very few Brahma temples in the world.",
          "Time your visit with the legendary Pushkar Camel Fair for a riot of colour, music and desert culture."]),
 dict(slug="nainital", name="Nainital", region="Uttarakhand", fb="lake",
   tagline="The lake district of the hills",
   hero="Naini Lake", gal=["Naina Devi Temple","Nainital","Tiffin Top"],
   dist="From Haridwar · 270 km", drive="6–7 hrs", best="Mar – Jun, Sep – Nov", car="Scorpio / Innova",
   about=["Nainital's emerald lake, ringed by forested ridges and the Naina Devi temple, is the quintessential Kumaon hill station.",
          "Great for family holidays — boating on the Naini, the cable car to Snow View and easy day-trips to Bhimtal and Mukteshwar."]),
 dict(slug="shirdi", name="Shirdi", region="Maharashtra", fb="temple",
   tagline="The abode of Sai Baba",
   hero="Shirdi", gal=["Sai Baba of Shirdi","Shani Shingnapur","Shirdi"],
   dist="From Haridwar · 1,500 km", drive="Fly + drive", best="All year", car="Airport transfer",
   about=["Shirdi, the home of the saint Sai Baba, draws millions to its Samadhi Mandir every year, regardless of faith.",
          "Most guests fly to Shirdi or Aurangabad — we handle the airport-to-temple transfers and local darshan logistics."]),
 dict(slug="dwarka", name="Dwarka", region="Gujarat", fb="temple",
   tagline="Krishna's golden kingdom",
   hero="Dwarkadhish Temple", gal=["Dwarka","Bet Dwarka","Nageshvara Jyotirlinga"],
   dist="From Haridwar · 1,560 km", drive="Fly + drive", best="Oct – Mar", car="Airport transfer",
   about=["Dwarka, one of the Char Dham and the legendary capital of Lord Krishna, rises on the Arabian Sea coast with the towering Dwarkadhish temple at its heart.",
          "Combine with the Nageshvara Jyotirlinga and the island shrine of Bet Dwarka for a complete coastal pilgrimage."]),
 dict(slug="somnath", name="Somnath", region="Gujarat", fb="temple",
   tagline="The first Jyotirlinga",
   hero="Somnath temple", gal=["Somnath","Gir National Park","Veraval"],
   dist="From Haridwar · 1,640 km", drive="Fly + drive", best="Oct – Mar", car="Airport transfer",
   about=["Somnath, the first among the twelve Jyotirlingas, stands rebuilt in glory on the Saurashtra shore, its evening sound-and-light show narrating a history of resilience.",
          "Pair the darshan with a safari in nearby Gir, the last home of the Asiatic lion."]),
]

# =====================================================================
# DATA — FLEET (24 cars). title = Wikipedia page for real model photo.
# =====================================================================
CARS = [
 # Hatchbacks
 dict(name="Maruti Suzuki Swift", title="Suzuki Swift", cls="Hatchback", fb="car", year="2024", fuel="Petrol", seats=4, bags=2, rate=4.7, price="₹11/km", tag="City Favourite"),
 dict(name="Maruti Suzuki WagonR", title="Suzuki Wagon R", cls="Hatchback", fb="car", year="2024", fuel="CNG", seats=4, bags=1, rate=4.5, price="₹10/km", tag="Most Economical"),
 dict(name="Hyundai i20", title="Hyundai i20", cls="Hatchback", fb="car", year="2024", fuel="Petrol", seats=4, bags=2, rate=4.6, price="₹12/km", tag=""),
 dict(name="Tata Tiago", title="Tata Tiago", cls="Hatchback", fb="car", year="2024", fuel="Petrol", seats=4, bags=1, rate=4.5, price="₹10/km", tag=""),
 # Sedans
 dict(name="Maruti Suzuki Dzire", title="Maruti Suzuki Dzire", cls="Sedan", fb="car", year="2024", fuel="Petrol", seats=4, bags=2, rate=4.9, price="₹13/km", tag="Most Booked"),
 dict(name="Honda Amaze", title="Honda Amaze", cls="Sedan", fb="car", year="2024", fuel="Petrol", seats=4, bags=2, rate=4.7, price="₹13/km", tag=""),
 dict(name="Hyundai Aura", title="Hyundai Aura", cls="Sedan", fb="car", year="2024", fuel="CNG", seats=4, bags=2, rate=4.6, price="₹12/km", tag=""),
 dict(name="Honda City", title="Honda City", cls="Sedan", fb="car", year="2024", fuel="Petrol", seats=4, bags=3, rate=4.8, price="₹16/km", tag="Executive"),
 dict(name="Hyundai Verna", title="Hyundai Verna", cls="Sedan", fb="car", year="2024", fuel="Diesel", seats=4, bags=3, rate=4.7, price="₹16/km", tag=""),
 dict(name="Skoda Slavia", title="Škoda Slavia", cls="Sedan", fb="car", year="2024", fuel="Petrol", seats=4, bags=3, rate=4.7, price="₹17/km", tag=""),
 # SUVs
 dict(name="Maruti Suzuki Ertiga", title="Suzuki Ertiga", cls="SUV", fb="suv", year="2024", fuel="Petrol", seats=6, bags=3, rate=4.7, price="₹17/km", tag="Family Pick"),
 dict(name="Toyota Innova Crysta", title="Toyota Innova", cls="SUV", fb="suv", year="2024", fuel="Diesel", seats=7, bags=4, rate=4.9, price="₹19/km", tag="Long-Drive King"),
 dict(name="Toyota Innova Hycross", title="Toyota Innova Hycross", cls="SUV", fb="suv", year="2024", fuel="Hybrid", seats=7, bags=4, rate=4.8, price="₹22/km", tag=""),
 dict(name="Mahindra Scorpio-N", title="Mahindra Scorpio-N", cls="SUV", fb="suv", year="2024", fuel="Diesel", seats=7, bags=4, rate=4.7, price="₹20/km", tag="Hill Tested"),
 dict(name="Mahindra XUV700", title="Mahindra XUV700", cls="SUV", fb="suv", year="2024", fuel="Diesel", seats=7, bags=4, rate=4.8, price="₹21/km", tag=""),
 dict(name="Tata Safari", title="Tata Safari (2021)", cls="SUV", fb="suv", year="2024", fuel="Diesel", seats=7, bags=4, rate=4.6, price="₹20/km", tag=""),
 dict(name="Kia Carens", title="Kia Carens", cls="SUV", fb="suv", year="2024", fuel="Diesel", seats=7, bags=3, rate=4.6, price="₹18/km", tag=""),
 dict(name="Maruti Suzuki Fronx", title="Maruti Suzuki Fronx", cls="SUV", fb="suv", year="2024", fuel="Petrol", seats=4, bags=2, rate=4.5, price="₹14/km", tag=""),
 # Tempo / Vans
 dict(name="Force Traveller", title="Force Traveller", cls="Tempo / Van", fb="van", year="2024", fuel="Diesel", seats=12, bags=10, rate=4.6, price="₹26/km", tag="Group Travel"),
 dict(name="Maruti Suzuki Eeco", title="Maruti Suzuki Eeco", cls="Tempo / Van", fb="van", year="2024", fuel="CNG", seats=7, bags=4, rate=4.4, price="₹15/km", tag=""),
 # Luxury
 dict(name="Toyota Fortuner", title="Toyota Fortuner", cls="Luxury", fb="luxury", year="2024", fuel="Diesel", seats=7, bags=4, rate=4.9, price="₹38/km", tag="Premium"),
 dict(name="Toyota Camry", title="Toyota Camry", cls="Luxury", fb="luxury", year="2024", fuel="Hybrid", seats=4, bags=3, rate=4.9, price="₹45/km", tag="VIP"),
 dict(name="Mercedes-Benz E-Class", title="Mercedes-Benz E-Class", cls="Luxury", fb="luxury", year="2023", fuel="Petrol", seats=4, bags=3, rate=5.0, price="₹70/km", tag="Wedding Special"),
 dict(name="BMW 5 Series", title="BMW 5 Series", cls="Luxury", fb="luxury", year="2023", fuel="Petrol", seats=4, bags=3, rate=5.0, price="₹72/km", tag=""),
]

# =====================================================================
# Extract shared HEAD / HEADER / FOOTER from index.html
# =====================================================================
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()

def slice_between(s, a, b, inc_b=True):
    i = s.index(a); j = s.index(b, i) + (len(b) if inc_b else 0)
    return s[i:j]

HEAD_INNER = slice_between(idx, "<head>", "</head>", False)[len("<head>"):]
# strip splash refs from shared head (splash only on home)
HEAD_INNER = HEAD_INNER.replace('<link rel="stylesheet" href="assets/splash.css"/>\n', "")
if "assets/motion.css" not in HEAD_INNER:
    HEAD_INNER += '\n<link rel="stylesheet" href="assets/motion.css"/>'

HEADER = slice_between(idx, "<!-- Top Bar -->", "</header>")
# remove the "Home" active underline so generated pages don't falsely highlight Home
HEADER = HEADER.replace("text-primary font-bold border-b-2 border-secondary pb-1",
                        "text-on-surface-variant hover:text-secondary transition-colors duration-200")
FOOTER = slice_between(idx, "<!-- Footer -->", "</footer>")
MOTION_JS = '<script src="assets/motion.js"></script>'

def page(title, body, desc=""):
    return ("""<!DOCTYPE html>
<html class="scroll-smooth" lang="en"><head>%s</head>
<body class="bg-surface text-on-surface font-body-md">
%s
%s
%s
</body></html>""" % (HEAD_INNER.replace("<title>Shiv Shakti Travels | Professional Corporate &amp; Individual Transport</title>",
                                        "<title>%s</title>" % title),
                     HEADER, body, FOOTER + "\n" + MOTION_JS))

print("Resolving destination images...")
for d in DEST:
    d["_hero"] = img(d["hero"], d["fb"])
    d["_gal"] = [img(t, d["fb"]) for t in d["gal"]]
print("Resolving car images...")
FP = "https://commons.wikimedia.org/wiki/Special:FilePath/%s?width=1100"
# direct overrides where the Wikipedia lead image is an old generation or wrong model
CAR_IMG_OVERRIDE = {
    "Maruti Suzuki WagonR": FP % urllib.parse.quote("2020 Maruti Suzuki Wagon R VXi (O) (India) front view.png"),
    "Tata Safari":          FP % urllib.parse.quote("Tata Safari 4x4 front.jpg"),
    "Kia Carens":           FP % urllib.parse.quote("KIA CARENS (UN) China.jpg"),
    "Toyota Innova Crysta": FP % urllib.parse.quote("Toyota Innova Crysta 2.4 Z front right.jpg"),
}
for c in CARS:
    c["_img"] = CAR_IMG_OVERRIDE.get(c["name"]) or img(c["title"], c["fb"])

# =====================================================================
# destinations.html
# =====================================================================
def dest_card(d):
    return f'''<a href="d-{d['slug']}.html" class="group block rounded-[28px] overflow-hidden bg-surface-container-lowest border border-outline-variant ss-lift">
<div class="relative h-72 overflow-hidden">
<img src="{d['_hero']}" alt="{d['name']}, {d['region']}" loading="lazy" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700"/>
<div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/15 to-transparent"></div>
<span class="absolute top-4 left-4 bg-secondary-container text-on-secondary-container text-label-sm px-3 py-1 rounded-full">{d['region']}</span>
<div class="absolute bottom-5 left-5 right-5 text-white">
<h3 class="font-headline-sm text-headline-sm font-bold">{d['name']}</h3>
<p class="text-sm opacity-85">{d['tagline']}</p>
</div></div>
<div class="p-6 flex items-center justify-between">
<span class="flex items-center gap-2 text-on-surface-variant text-label-sm"><span class="material-symbols-outlined text-[18px] text-secondary">distance</span>{d['dist']}</span>
<span class="text-secondary font-bold flex items-center gap-1 group-hover:translate-x-1 transition-transform">Explore <span class="material-symbols-outlined">trending_flat</span></span>
</div></a>'''

dest_body = f'''<main>
<section class="bg-[#FFFBF5] py-16 md:py-20 px-margin-desktop">
<div class="max-w-container-max mx-auto text-center">
<div class="flex items-center justify-center gap-3 mb-5">
<span class="w-10 h-[1px] bg-secondary"></span>
<span class="font-label-lg text-label-lg text-secondary tracking-widest uppercase">Sacred Journeys</span>
<span class="w-10 h-[1px] bg-secondary"></span></div>
<h1 class="font-display-lg text-display-lg md:text-[56px] md:leading-[64px] text-primary mb-6">India's Most Iconic <span class="italic font-normal text-secondary">Destinations</span></h1>
<p class="font-body-lg text-body-lg text-on-surface-variant max-w-2xl mx-auto">From the ghats of Kashi to the Himalayan Char Dham — {len(DEST)} hand-picked circuits, each with a verified driver, fixed transparent pricing and a vehicle matched to the terrain.</p>
</div></section>
<section class="py-section-gap px-margin-desktop bg-surface">
<div class="max-w-container-max mx-auto grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
{''.join(dest_card(d) for d in DEST)}
</div></section>
<section class="px-margin-desktop pb-section-gap bg-surface">
<div class="max-w-container-max mx-auto bg-primary text-on-primary rounded-[40px] p-12 text-center relative overflow-hidden">
<div class="absolute -top-16 -right-16 w-72 h-72 bg-secondary rounded-full opacity-10 blur-3xl"></div>
<h2 class="font-headline-md text-headline-md mb-4 relative">Don't see your destination?</h2>
<p class="text-on-primary-container max-w-xl mx-auto mb-8 relative">We drive anywhere in India. Tell us where you need to be and we'll design a custom itinerary with the right vehicle and a trusted chauffeur.</p>
<a href="contact.html" class="relative inline-flex items-center gap-2 bg-secondary text-white font-label-lg text-label-lg px-8 py-4 rounded-full hover:bg-white hover:text-primary transition-colors">Plan a Custom Trip <span class="material-symbols-outlined">arrow_forward</span></a>
</div></section>
</main>'''

open(os.path.join(ROOT, "destinations.html"), "w", encoding="utf-8").write(
    page("Popular Destinations | Shiv Shakti Tours &amp; Travels", dest_body))

# =====================================================================
# d-<slug>.html  (one per destination, NOT in navbar)
# =====================================================================
def detail_page(d, alld):
    rel = [x for x in alld if x["slug"] != d["slug"]]
    rel = rel[:3] if alld.index(d) < len(alld) - 3 else rel[-3:]
    facts = [("distance", "Distance", d["dist"].replace("From Haridwar · ", "")),
             ("schedule", "Drive Time", d["drive"]),
             ("wb_sunny", "Best Season", d["best"]),
             ("directions_car", "Suggested Car", d["car"])]
    facts_html = "".join(f'''<div class="flex-1 min-w-[150px] flex items-center gap-4 px-6 py-5">
<span class="material-symbols-outlined text-secondary text-3xl">{ic}</span>
<div><div class="text-label-sm text-on-surface-variant uppercase tracking-wide text-[11px]">{lbl}</div>
<div class="font-bold text-primary">{val}</div></div></div>''' for ic, lbl, val in facts)
    about_html = "".join(f'<p class="font-body-lg text-body-lg text-on-surface-variant mb-5">{p}</p>' for p in d["about"])
    g = d["_gal"]
    # large editorial gallery (1 wide + 2 stacked)
    gallery = f'''<div class="grid grid-cols-1 md:grid-cols-3 gap-4 mt-12">
<img src="{hi_res(g[0],1200)}" alt="{d['name']} view 1" loading="lazy" class="md:col-span-2 w-full h-72 md:h-[28rem] object-cover rounded-[28px] ss-lift"/>
<div class="grid grid-rows-2 gap-4">
<img src="{hi_res(g[1],900)}" alt="{d['name']} view 2" loading="lazy" class="w-full h-44 md:h-[13.5rem] object-cover rounded-[28px] ss-lift"/>
<img src="{hi_res(g[2],900)}" alt="{d['name']} view 3" loading="lazy" class="w-full h-44 md:h-[13.5rem] object-cover rounded-[28px] ss-lift"/>
</div></div>''' if len(g) >= 3 else ""
    rel_html = "".join(f'''<a href="d-{r['slug']}.html" class="group relative h-64 rounded-[28px] overflow-hidden block ss-lift">
<img src="{r['_hero']}" alt="{r['name']}" loading="lazy" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700"/>
<div class="absolute inset-0 bg-gradient-to-t from-black/85 via-black/10 to-transparent"></div>
<span class="absolute top-4 left-4 bg-white/15 backdrop-blur text-white text-label-sm px-3 py-1 rounded-full">{r['region']}</span>
<div class="absolute bottom-5 left-5 right-5 text-white"><h4 class="font-bold text-lg">{r['name']}</h4><p class="text-sm opacity-80">{r['tagline']}</p></div></a>''' for r in rel)

    body = f'''<main>
<section class="relative h-[72vh] min-h-[480px] overflow-hidden">
<img src="{hi_res(d['_hero'],1800)}" alt="{d['name']}" class="absolute inset-0 w-full h-full object-cover"/>
<div class="absolute inset-0 bg-gradient-to-t from-primary via-primary/45 to-primary/10"></div>
<div class="absolute inset-0 flex items-end">
<div class="max-w-container-max mx-auto w-full px-margin-desktop pb-16">
<a href="destinations.html" class="inline-flex items-center gap-2 text-white/80 hover:text-white mb-6 text-label-lg"><span class="material-symbols-outlined">arrow_back</span> All Destinations</a>
<span class="flex items-center gap-3 mb-4"><span class="w-8 h-[1px] bg-secondary-fixed"></span><span class="font-label-lg text-label-lg text-secondary-fixed tracking-widest uppercase">{d['region']}</span></span>
<h1 class="font-display-lg text-display-lg md:text-[68px] md:leading-[72px] text-white max-w-3xl">{d['name']}</h1>
<p class="font-body-lg text-body-lg text-white/85 italic mt-4 max-w-xl">{d['tagline']}</p>
</div></div></section>

<!-- floating stats strip -->
<section class="px-margin-desktop bg-surface">
<div class="max-w-container-max mx-auto -mt-12 relative z-10">
<div class="bg-surface-container-lowest rounded-[28px] shadow-xl border border-outline-variant flex flex-wrap divide-y md:divide-y-0 md:divide-x divide-outline-variant overflow-hidden">{facts_html}</div>
</div></section>

<section class="py-section-gap px-margin-desktop bg-surface">
<div class="max-w-container-max mx-auto">
<div class="max-w-3xl">
<span class="font-label-lg text-label-lg text-secondary tracking-widest uppercase">The Journey</span>
<h2 class="font-headline-md text-headline-md text-primary mt-3 mb-6">About {d['name']}</h2>
{about_html}
</div>
{gallery}
</div></section>

<!-- premium CTA band -->
<section class="px-margin-desktop pb-section-gap bg-surface">
<div class="max-w-container-max mx-auto bg-primary text-on-primary rounded-[40px] p-12 md:p-16 relative overflow-hidden text-center">
<div class="absolute -top-20 -right-20 w-80 h-80 bg-secondary rounded-full opacity-10 blur-3xl"></div>
<div class="relative">
<h2 class="font-headline-md text-headline-md mb-4">Ready to travel to {d['name']}?</h2>
<p class="text-on-primary-container max-w-xl mx-auto mb-8">Tell us your dates and group size &mdash; we&rsquo;ll match the right vehicle, a verified chauffeur and a fixed, transparent fare.</p>
<div class="flex flex-wrap gap-4 justify-center">
<a href="contact.html" class="inline-flex items-center gap-2 bg-secondary text-white font-label-lg text-label-lg px-8 py-4 rounded-full hover:bg-white hover:text-primary transition-colors">Plan This Journey <span class="material-symbols-outlined">arrow_outward</span></a>
<a href="https://wa.me/919000012345" class="inline-flex items-center gap-2 border border-white/30 text-white font-label-lg text-label-lg px-8 py-4 rounded-full hover:bg-white/10 transition-colors"><span class="material-symbols-outlined">chat</span> WhatsApp Us</a>
</div></div>
</div></section>

<section class="py-section-gap px-margin-desktop bg-surface-container-low">
<div class="max-w-container-max mx-auto">
<h2 class="font-headline-md text-headline-md text-primary mb-10">Other Sacred Journeys</h2>
<div class="grid grid-cols-1 md:grid-cols-3 gap-6">{rel_html}</div>
</div></section>
</main>'''
    open(os.path.join(ROOT, f"d-{d['slug']}.html"), "w", encoding="utf-8").write(
        page(f"{d['name']} | Shiv Shakti Tours &amp; Travels", body))

for d in DEST:
    detail_page(d, DEST)

# =====================================================================
# fleet.html  (24 cars, grouped)
# =====================================================================
CLASSES = ["Hatchback", "Sedan", "SUV", "Tempo / Van", "Luxury"]
CLS_ICON = {"Hatchback":"directions_car","Sedan":"directions_car","SUV":"airport_shuttle","Tempo / Van":"airport_shuttle","Luxury":"diamond"}
def cslug(cls): return cls.lower().replace(" / ", "-").replace(" ", "-")

def car_card(c):
    badge = f'<div class="absolute top-4 right-4 bg-primary text-white text-label-sm px-3 py-1 rounded-full shadow">{c["tag"]}</div>' if c["tag"] else ""
    specs = "".join(f'''<span class="flex items-center gap-1 text-label-sm text-on-surface-variant bg-surface-container px-3 py-1 rounded-full">
<span class="material-symbols-outlined text-[16px]">{ic}</span> {v}</span>''' for ic, v in
        [("local_gas_station", c["fuel"]), ("airline_seat_recline_normal", f'{c["seats"]} Seats'), ("work", f'{c["bags"]} Bags'), ("ac_unit", "AC")])
    return f'''<div class="ss-car bg-surface-container-lowest rounded-3xl border border-outline-variant overflow-hidden group hover:border-secondary transition-colors ss-lift" data-ss-class="{cslug(c['cls'])}">
<div class="aspect-video relative overflow-hidden bg-surface-container">
<img src="{c['_img']}" alt="{c['name']}" loading="lazy" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"/>
{badge}
<span class="absolute bottom-3 left-3 bg-white/90 backdrop-blur text-primary text-label-sm font-bold px-3 py-1 rounded-full">{c['cls']}</span>
</div>
<div class="p-7">
<div class="flex justify-between items-start mb-1">
<h3 class="font-headline-sm text-headline-sm text-primary">{c['name']}</h3>
<div class="flex items-center gap-1 text-secondary"><span class="material-symbols-outlined text-[18px]">star</span><span class="font-bold">{c['rate']}</span></div></div>
<p class="text-label-sm text-on-surface-variant mb-5">{c['year']} Model &middot; {c['fuel']}</p>
<div class="flex flex-wrap gap-2 mb-6">{specs}</div>
<div class="flex items-center justify-between">
<div><span class="font-bold text-primary text-lg">{c['price']}</span><span class="text-label-sm text-on-surface-variant"> + taxes</span></div>
<a href="contact.html" class="px-5 py-3 bg-primary text-white rounded-xl font-bold text-label-lg hover:bg-secondary transition-colors">Reserve</a>
</div></div></div>'''

def chip(label, slug, active=False):
    cls = ("bg-primary text-white border-primary" if active
           else "bg-surface-container-lowest text-primary border-outline-variant hover:border-secondary")
    cnt = len(CARS) if slug == "all" else len([c for c in CARS if cslug(c["cls"]) == slug])
    return f'''<button type="button" data-ss-filter="{slug}" class="ss-chip {cls} border font-label-lg text-label-lg px-5 py-2.5 rounded-full transition-colors flex items-center gap-2">{label}<span class="text-[11px] opacity-70">{cnt}</span></button>'''

chips = chip("All Vehicles", "all", True) + "".join(chip(cl, cslug(cl)) for cl in CLASSES)
hero_car = [c['_img'] for c in CARS if c['name']=='Toyota Fortuner'][0]
fleet_body = f'''<main>
<section class="relative overflow-hidden bg-primary text-on-primary">
<img src="{hi_res(hero_car,1800)}" alt="" class="absolute inset-0 w-full h-full object-cover opacity-25"/>
<div class="absolute inset-0 bg-gradient-to-r from-primary via-primary/90 to-primary/40"></div>
<div class="relative max-w-container-max mx-auto px-margin-desktop py-20 md:py-28">
<div class="flex items-center gap-3 mb-5"><span class="w-10 h-[1px] bg-secondary-fixed"></span><span class="font-label-lg text-label-lg text-secondary-fixed tracking-widest uppercase">The Fleet &middot; {len(CARS)} Vehicles</span></div>
<h1 class="font-display-lg text-display-lg md:text-[64px] md:leading-[68px] max-w-3xl">A Vehicle for <span class="italic font-normal text-secondary-fixed">Every Journey</span></h1>
<p class="font-body-lg text-body-lg text-on-primary-container/90 max-w-2xl mt-6">From economical CNG hatchbacks to a chauffeured Mercedes for the wedding day &mdash; every car is GPS-tracked, insured, sanitised and maintained to one premium standard.</p>
<div class="flex flex-wrap gap-6 mt-10">
<div><div class="text-3xl font-bold text-secondary-fixed">200+</div><div class="text-label-sm uppercase tracking-wide text-on-primary-container/80">Managed Cars</div></div>
<div><div class="text-3xl font-bold text-secondary-fixed">5</div><div class="text-label-sm uppercase tracking-wide text-on-primary-container/80">Vehicle Classes</div></div>
<div><div class="text-3xl font-bold text-secondary-fixed">24/7</div><div class="text-label-sm uppercase tracking-wide text-on-primary-container/80">On Call</div></div>
</div></div></section>

<section class="py-section-gap px-margin-desktop bg-surface">
<div class="max-w-container-max mx-auto" data-ss-fleet>
<div class="sticky top-[72px] z-30 bg-surface/90 backdrop-blur-md py-4 -mx-2 px-2 mb-10 rounded-2xl">
<div class="flex flex-wrap items-center gap-3">
<span class="material-symbols-outlined text-on-surface-variant mr-1">filter_list</span>
{chips}
</div></div>
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8" data-ss-grid>{''.join(car_card(c) for c in CARS)}</div>
<p class="hidden text-center text-on-surface-variant py-16" data-ss-empty>No vehicles in this class yet.</p>
</div></section>

<section class="px-margin-desktop pb-section-gap bg-surface">
<div class="max-w-container-max mx-auto bg-primary text-on-primary rounded-[40px] p-12 grid md:grid-cols-2 gap-10 items-center relative overflow-hidden">
<div class="absolute -bottom-16 -left-16 w-72 h-72 bg-secondary rounded-full opacity-10 blur-3xl"></div>
<div class="relative"><h2 class="font-headline-md text-headline-md mb-4">Need 20, 50 or 400 cars?</h2>
<p class="text-on-primary-container">We run dedicated corporate fleets &mdash; managing employee transport and event logistics at scale through our verified vendor network, with a single monthly invoice and a live tracking dashboard.</p></div>
<div class="relative flex md:justify-end"><a href="contact.html" class="inline-flex items-center gap-2 bg-secondary text-white font-label-lg text-label-lg px-8 py-4 rounded-full hover:bg-white hover:text-primary transition-colors">Talk to Corporate Desk <span class="material-symbols-outlined">arrow_outward</span></a></div>
</div></section>
</main>'''

open(os.path.join(ROOT, "fleet.html"), "w", encoding="utf-8").write(
    page("Our Fleet | Shiv Shakti Tours &amp; Travels", fleet_body))

print("Generated: destinations.html, %d detail pages, fleet.html" % len(DEST))
# image health report
miss = [d["hero"] for d in DEST if not wiki_img(d["hero"])] + [c["title"] for c in CARS if not wiki_img(c["title"])]
print("Fell back to stock for:", miss if miss else "none")
