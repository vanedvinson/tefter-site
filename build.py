import random
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://tefterapps.app"
EMAIL = "support@tefterapps.app"
YEAR = 2026

LOGO = (
    '<svg viewBox="0 0 64 64" aria-hidden="true">'
    '<rect width="64" height="64" rx="15" fill="#435334"/>'
    '<rect x="13" y="11" width="40" height="42" rx="6" fill="#FAF1E4"/>'
    '<rect x="13" y="11" width="8" height="42" rx="4" fill="#C9D9B4"/>'
    '<rect x="26" y="19" width="7" height="7" rx="1.6" fill="#C9D9B4"/>'
    '<rect x="36" y="19" width="7" height="7" rx="1.6" fill="#9EB384"/>'
    '<rect x="26" y="29" width="7" height="7" rx="1.6" fill="#6E8C52"/>'
    '<rect x="36" y="29" width="7" height="7" rx="1.6" fill="#435334"/>'
    '<rect x="26" y="39" width="7" height="7" rx="1.6" fill="#9EB384"/>'
    '<rect x="36" y="39" width="7" height="7" rx="1.6" fill="#6E8C52"/>'
    "</svg>"
)

ICONS = {
    "account": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/><path d="M3 3l18 18"/>',
    "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/><path d="M3 3l18 18"/>',
    "export": '<path d="M12 3v12"/><path d="M7 8l5-5 5 5"/><path d="M5 14v6h14v-6"/>',
    "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    "leaf": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19l8-8"/>',
}


def icon(name):
    return (
        '<span class="mark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        f"{ICONS[name]}</svg></span>"
    )


def heatmap():
    rng = random.Random(7)
    cells = []
    for week in range(26):
        for day in range(7):
            p = 0.35 + week / 26 * 0.5
            r = rng.random()
            if r > p + 0.1:
                level = 0 if rng.random() < 0.5 else 1
            elif r > p - 0.15:
                level = 2
            else:
                level = 3 if rng.random() < 0.55 else 4
            cells.append(f'<i class="l{level}"></i>' if level else "<i></i>")
    return f'<div class="heat" role="img" aria-hidden="true">{"".join(cells)}</div>'


APPS = [
    ("body", "mera", "#435334"),
    ("body", "melem", "#2F6F7E"),
    ("body", "mena", "#A3476B"),
    ("mind", "tayna", "#3E4A7A"),
    ("mind", "talas", "#2F6E9E"),
    ("mind", "ritam", "#B5752A"),
    ("home", "tava", "#A8502F"),
    ("home", "shapa", "#7A5A3A"),
    ("home", "leya", "#4E7F45"),
]

LANGUAGES = ["English", "Srpski", "Deutsch", "Français", "Español", "Italiano", "Português (Brasil)"]

T = {
    "en": {
        "html_lang": "en",
        "prefix": "",
        "other": "sr",
        "other_label": "Srpski",
        "skip": "Skip to content",
        "nav_apps": "Apps",
        "nav_promises": "Promises",
        "nav_faq": "Questions",
        "home_title": "Tefter — apps that keep your data on your phone",
        "home_desc": "Tefter is a family of small, private apps for food, health, habits, journaling and home. No account, no server, no ads: your data stays on your phone.",
        "eyebrow": "Private apps, one ledger",
        "h1": "Your notes stay in your pocket.",
        "lead": "Tefter is a family of small apps for food, health, habits, journaling and home. No account, no server, no ads. Everything you enter stays on your phone, and you can take it with you whenever you like.",
        "cta1": "Meet Mera",
        "cta2": "See all apps",
        "ledger_span": "last 26 weeks",
        "legend_lo": "off target",
        "legend_hi": "on target",
        "story_h": "What is a tefter?",
        "story_quote": "A tefter is the little ledger a Balkan shopkeeper kept behind the counter. Everything worth remembering went in, and it never left the shop.",
        "story_p": [
            "Every Tefter app is one page of that ledger: what you eat, how you feel, which medicine is due, when the tomatoes need water. And the ledger stays with you, on your phone, not on someone else's server.",
            "The word reads the same in English, Bosnian, Serbian and Croatian: <em>TEF-ter</em>. Its cousin <em>defter</em> is still in everyday use in Turkish.",
        ],
        "promises_h": "Six promises",
        "promises_lead": "Every Tefter app is built on the same rules.",
        "promises": [
            ("account", "No account", "Open the app and start. No email, no sign-in, no password to forget."),
            ("phone", "Stays on your phone", "Your data lives in a local database on your device. There is no server to send it to."),
            ("eye", "Nothing watching", "No ads, no analytics, no trackers and no third-party code that phones home."),
            ("export", "Always exportable", "Export to JSON or CSV at any time, or keep automatic encrypted backups in a folder you choose."),
            ("tag", "Pay once", "Free to download with a one-time unlock. No subscriptions. Mera is free."),
            ("leaf", "Calm by design", "No streaks, no guilt, no red numbers. Reminders are optional and off by default."),
        ],
        "apps_h": "The apps",
        "apps_lead": "Nine apps in three groups. Mera comes first; the others are being built on the same foundation.",
        "groups": {
            "body": ("Body", "food, health, cycle"),
            "mind": ("Mind", "journal, mood, habits"),
            "home": ("Home", "kitchen, pets, garden"),
        },
        "apps": {
            "mera": "A food log with your own meals, your macros and the whole year on one screen.",
            "melem": "Medicine reminders, blood pressure and blood sugar, for you and your family.",
            "mena": "Period and cycle tracking that never leaves your phone.",
            "tayna": "A private journal, locked with a PIN or biometrics.",
            "talas": "Track your mood and see what lifts it and what weighs it down.",
            "ritam": "Habits without pressure: a gentle rhythm instead of streaks.",
            "tava": "Your recipes, a weekly meal plan and a shopping list made from it.",
            "shapa": "Vaccines, medicine, vet visits and weight for every pet.",
            "leya": "Watering, sowing and harvest for your garden and houseplants.",
        },
        "soon": "Coming soon",
        "wip": "In the works",
        "faq_h": "Questions",
        "faq": [
            ("Where is my data stored?", "In a database inside the app, on your phone. It is never uploaded anywhere, and we have no servers that could receive it."),
            ("What happens if I lose my phone?", "Your data goes with it unless you have a backup. Every app lets you export a file whenever you want, and can save automatic backups, optionally encrypted, to a folder you pick, such as one that syncs to your own cloud. Import that file on your new phone and everything is back."),
            ("Can you see what I write?", "No. Nothing you enter ever reaches us. That is not a setting; it is how the apps are built."),
            ("Why no subscription?", "An app that runs on your phone costs us nothing per month to keep running, so it should not cost you anything per month either. You pay once and it is yours."),
            ("Does this website track me?", "No. No cookies, no analytics, no external fonts or scripts. It is a handful of plain HTML pages."),
            ("Who makes Tefter?", f'Tefter is made by an independent developer. Questions and ideas are welcome at <a href="mailto:{EMAIL}">{EMAIL}</a>.'),
        ],
        "foot_privacy": "Mera privacy policy",
        "foot_note": "No cookies, no analytics.",
        "mera_title": "Mera — macros & heatmap · Tefter",
        "mera_desc": "Mera is a simple food log with no food database and no account. Your meals, your macros, the whole year on one screen. All data stays on your phone.",
        "mera_sub": "Macros & heatmap",
        "mera_lead": "A simple food log with no food database and no account. You enter only what you actually eat, and after a few days logging takes seconds.",
        "mera_status": "Coming soon to the App Store and Google Play",
        "mera_free": "Free",
        "mera_features_h": "What it does",
        "mera_features": [
            ("Your own library", "Presets (name + macros) and recipes built from your own ingredients per 100 g."),
            ("Fast logging", "Most-used meals for each part of the day, day templates, copy yesterday, and barcode scanning against your own library."),
            ("The whole year on one screen", "A heatmap where the strongest green means you hit your target, not that you ate the least. Days with too little intake get a neutral colour."),
            ("Colour-blind palette", "And a legend that is always visible."),
            ("Weight trend", "A moving average that smooths out daily swings, plus body measurements and progress photos that stay on your phone."),
            ("Calculators", "BMI, basal metabolic rate and daily expenditure, with sources listed."),
            ("Widget", "Today's intake and the last five weeks on your home screen."),
            ("Metric or imperial", "kg and cm, or lb, ft, in and oz."),
        ],
        "mera_data_h": "Your data",
        "mera_data": [
            ("Stays on your phone", "Everything is stored in a database on your phone. No account, ads or analytics."),
            ("Export any time", "A full backup (JSON), or your food log and weight (CSV), whenever you like."),
            ("Automatic backups", "Saved to a folder you choose, optionally encrypted with a password (AES-256-GCM)."),
            ("App lock", "Lock Mera with a PIN or biometrics."),
        ],
        "mera_privacy_link": "Read the privacy policy",
        "mera_langs_h": "Languages",
        "mera_note": "Mera is not medical advice and does not diagnose. All calculations are estimates. Before changing your diet, or if you have a health condition, consult a doctor or dietitian. The app is intended for adults.",
        "support_h": "Support",
        "support_p": f'Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. Mention your phone model and which language the app is in.',
        "support_faq": [
            ("How do I move to a new phone?", "On the old phone open Settings → Backup &amp; export → Export backup (JSON) and save the file somewhere the new phone can reach. On the new phone install Mera and choose Import backup (JSON) on the same screen."),
            ("How do I delete all my data?", "Settings → Backup &amp; export → Delete all data, or simply uninstall the app. There is no copy anywhere else."),
            ("Reminders don't arrive on Android.", "Some phones stop apps in the background to save battery. Allow Mera to run without battery restrictions in your phone's settings."),
        ],
        "nf_title": "Page not found · Tefter",
        "nf_h": "This page is not in the ledger.",
        "nf_p": "The address may be wrong, or the page has moved.",
        "nf_home": "Go to the home page",
    },
    "sr": {
        "html_lang": "sr-Latn",
        "prefix": "/sr",
        "other": "en",
        "other_label": "English",
        "skip": "Preskoči na sadržaj",
        "nav_apps": "Aplikacije",
        "nav_promises": "Obećanja",
        "nav_faq": "Pitanja",
        "home_title": "Tefter — aplikacije koje čuvaju podatke na tvom telefonu",
        "home_desc": "Tefter je porodica malih, privatnih aplikacija za ishranu, zdravlje, navike, dnevnik i kuću. Bez naloga, bez servera, bez reklama: podaci ostaju na tvom telefonu.",
        "eyebrow": "Privatne aplikacije, jedan tefter",
        "h1": "Tvoje beleške ostaju u tvom džepu.",
        "lead": "Tefter je porodica malih aplikacija za ishranu, zdravlje, navike, dnevnik i kuću. Bez naloga, bez servera, bez reklama. Sve što uneseš ostaje na tvom telefonu, a možeš da ga poneseš kad god poželiš.",
        "cta1": "Upoznaj Meru",
        "cta2": "Sve aplikacije",
        "ledger_span": "poslednjih 26 nedelja",
        "legend_lo": "daleko od cilja",
        "legend_hi": "u cilju",
        "story_h": "Šta je tefter?",
        "story_quote": "Tefter je teka koju je dućandžija držao ispod tezge. U nju se upisivalo sve što treba zapamtiti, i nikad nije izlazila iz dućana.",
        "story_p": [
            "Svaka Tefter aplikacija je jedan list tog teftera: šta jedeš, kako se osećaš, koji lek je na redu, kad paradajz treba zaliti. A tefter ostaje kod tebe, na telefonu, a ne na tuđem serveru.",
            "Reč se isto čita na bosanskom, srpskom, hrvatskom i engleskom, a njen rođak <em>defter</em> i danas je u svakodnevnoj upotrebi u turskom.",
        ],
        "promises_h": "Šest obećanja",
        "promises_lead": "Sve Tefter aplikacije prave se po istim pravilima.",
        "promises": [
            ("account", "Bez naloga", "Otvoriš aplikaciju i kreneš. Bez mejla, bez prijave, bez lozinke koju ćeš zaboraviti."),
            ("phone", "Ostaje na telefonu", "Podaci su u lokalnoj bazi na tvom uređaju. Ne postoji server na koji bi otišli."),
            ("eye", "Niko ne gleda", "Bez reklama, bez analitike, bez alata za praćenje i bez tuđeg koda koji šalje podatke."),
            ("export", "Izvoz uvek", "Izvezi u JSON ili CSV kad god hoćeš, ili čuvaj automatske šifrovane kopije u folderu koji izabereš."),
            ("tag", "Plaćaš jednom", "Preuzimanje je besplatno, otključavanje se plaća jednom. Bez pretplate. Mera je besplatna."),
            ("leaf", "Bez pritiska", "Bez nizova, bez griže savesti, bez crvenih brojeva. Podsetnici su opcioni i podrazumevano isključeni."),
        ],
        "apps_h": "Aplikacije",
        "apps_lead": "Devet aplikacija u tri grupe. Mera je prva, a ostale se prave na istim temeljima.",
        "groups": {
            "body": ("Telo", "ishrana, zdravlje, ciklus"),
            "mind": ("Um", "dnevnik, raspoloženje, navike"),
            "home": ("Dom", "kuhinja, ljubimci, bašta"),
        },
        "apps": {
            "mera": "Dnevnik ishrane sa tvojim obrocima, makroima i celom godinom na jednom ekranu.",
            "melem": "Podsetnici za lekove, pritisak i šećer, za tebe i porodicu.",
            "mena": "Praćenje ciklusa koje nikad ne napušta telefon.",
            "tayna": "Privatni dnevnik, zaključan PIN-om ili biometrijom.",
            "talas": "Prati raspoloženje i vidi šta te diže, a šta vuče dole.",
            "ritam": "Navike bez pritiska: blag ritam umesto nizova.",
            "tava": "Tvoji recepti, nedeljni plan obroka i spisak za kupovinu iz plana.",
            "shapa": "Vakcine, lekovi, posete veterinaru i težina za svakog ljubimca.",
            "leya": "Zalivanje, setva i berba za baštu i sobne biljke.",
        },
        "soon": "Uskoro",
        "wip": "U izradi",
        "faq_h": "Pitanja",
        "faq": [
            ("Gde se čuvaju moji podaci?", "U bazi unutar aplikacije, na tvom telefonu. Nikad se nigde ne šalju, a mi nemamo servere koji bi ih primili."),
            ("Šta ako izgubim telefon?", "Podaci odlaze sa njim, osim ako imaš rezervnu kopiju. Svaka aplikacija nudi izvoz fajla kad god hoćeš, a može i sama da čuva automatske kopije, po želji šifrovane, u folderu koji izabereš, na primer u onom koji se sinhronizuje sa tvojim oblakom. Uvezeš fajl na novom telefonu i sve je tu."),
            ("Možete li da vidite šta upisujem?", "Ne. Ništa što uneseš ne stiže do nas. To nije podešavanje, nego način na koji su aplikacije napravljene."),
            ("Zašto nema pretplate?", "Aplikacija koja radi na tvom telefonu nama ne pravi mesečni trošak, pa ne treba ni tebi. Platiš jednom i tvoja je."),
            ("Da li me ovaj sajt prati?", "Ne. Bez kolačića, bez analitike, bez spoljnih fontova i skripti. Ovo je nekoliko običnih HTML stranica."),
            ("Ko pravi Tefter?", f'Tefter pravi nezavisni programer. Pitanja i ideje su dobrodošli na <a href="mailto:{EMAIL}">{EMAIL}</a>.'),
        ],
        "foot_privacy": "Politika privatnosti Mere",
        "foot_note": "Bez kolačića, bez analitike.",
        "mera_title": "Mera — makroi i heatmap · Tefter",
        "mera_desc": "Mera je jednostavan dnevnik ishrane bez baze namirnica i bez naloga. Tvoji obroci, tvoji makroi, cela godina na jednom ekranu. Svi podaci ostaju na telefonu.",
        "mera_sub": "Makroi i heatmap",
        "mera_lead": "Jednostavan dnevnik ishrane bez baze namirnica i bez naloga. Unosiš samo ono što stvarno jedeš, a posle nekoliko dana dnevni unos traje par sekundi.",
        "mera_status": "Uskoro na App Store-u i Google Play-u",
        "mera_free": "Besplatna",
        "mera_features_h": "Šta radi",
        "mera_features": [
            ("Tvoja biblioteka", "Preseti (naziv + makroi) i recepti od tvojih namirnica na 100 g."),
            ("Brz unos", "Najčešći obroci za svaki deo dana, šabloni dana, kopiranje jučerašnjeg dana i skeniranje bar-koda u tvojoj biblioteci."),
            ("Cela godina na jednom ekranu", "Heatmap u kom najjača zelena znači da si pogodio cilj, a ne da si jeo najmanje. Dani sa premalim unosom dobijaju neutralnu boju."),
            ("Paleta za daltoniste", "I legenda koja je uvek vidljiva."),
            ("Trend težine", "Pokretni prosek koji ublažava dnevne oscilacije, uz mere tela i fotografije napretka koje ostaju na telefonu."),
            ("Kalkulatori", "BMI, bazalni metabolizam i dnevna potrošnja, sa navedenim izvorima."),
            ("Widget", "Današnji unos i poslednjih pet nedelja na početnom ekranu."),
            ("Metrički ili imperijalni", "kg i cm, ili lb, ft, in i oz."),
        ],
        "mera_data_h": "Tvoji podaci",
        "mera_data": [
            ("Ostaju na telefonu", "Sve se čuva u bazi na tvom telefonu. Nema naloga, reklama ni analitike."),
            ("Izvoz kad god hoćeš", "Cela rezervna kopija (JSON), ili dnevnik i težina (CSV)."),
            ("Automatske kopije", "U folder koji izabereš, po želji šifrovane lozinkom (AES-256-GCM)."),
            ("Zaključavanje", "Zaključaj Meru PIN-om ili biometrijom."),
        ],
        "mera_privacy_link": "Pročitaj politiku privatnosti",
        "mera_langs_h": "Jezici",
        "mera_note": "Mera nije medicinski savet i ne postavlja dijagnozu. Svi proračuni su procene. Pre promene ishrane, ili ako imaš zdravstveno stanje, posavetuj se sa lekarom ili nutricionistom. Aplikacija je namenjena odraslima.",
        "support_h": "Podrška",
        "support_p": f'Piši na <a href="mailto:{EMAIL}">{EMAIL}</a>. Navedi model telefona i na kom jeziku koristiš aplikaciju.',
        "support_faq": [
            ("Kako da pređem na nov telefon?", "Na starom telefonu otvori Podešavanja → Rezervna kopija i izvoz → Izvezi rezervnu kopiju (JSON) i sačuvaj fajl negde gde mu nov telefon može pristupiti. Na novom telefonu instaliraj Meru i na istom ekranu izaberi Uvezi rezervnu kopiju (JSON)."),
            ("Kako da obrišem sve podatke?", "Podešavanja → Rezervna kopija i izvoz → Obriši sve podatke, ili jednostavno obriši aplikaciju. Kopija ne postoji nigde drugde."),
            ("Podsetnici ne stižu na Androidu.", "Neki telefoni gase aplikacije u pozadini da bi štedeli bateriju. U podešavanjima telefona dozvoli Meri rad bez ograničenja baterije."),
        ],
        "nf_title": "Stranica nije pronađena · Tefter",
        "nf_h": "Ove stranice nema u tefteru.",
        "nf_p": "Adresa je možda pogrešna, ili je stranica premeštena.",
        "nf_home": "Na početnu stranicu",
    },
}


def esc_attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def page(lang, path, title, desc, body, alt_path=None):
    t = T[lang]
    url = SITE + path
    alternates = ""
    switch = ""
    if alt_path is not None:
        en_path = path if lang == "en" else alt_path
        sr_path = path if lang == "sr" else alt_path
        alternates = (
            f'<link rel="alternate" hreflang="en" href="{SITE}{en_path}">\n'
            f'<link rel="alternate" hreflang="sr-Latn" href="{SITE}{sr_path}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{en_path}">\n'
        )
        switch = f'<a class="lang" href="{alt_path}" hreflang="{T[t["other"]]["html_lang"]}" lang="{T[t["other"]]["html_lang"]}">{t["other_label"]}</a>'
    home = t["prefix"] + "/"
    return f"""<!doctype html>
<html lang="{t['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{esc_attr(desc)}">
<link rel="canonical" href="{url}">
{alternates}<meta property="og:type" content="website">
<meta property="og:site_name" content="Tefter">
<meta property="og:title" content="{esc_attr(title)}">
<meta property="og:description" content="{esc_attr(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/tefter-512.png">
<meta name="theme-color" content="#f3f0e9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121413" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/tefter.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/tefter-180.png">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="site-head">
<div class="wrap">
<a class="brand" href="{home}">{LOGO}<span>Tefter</span></a>
<nav class="nav">
<a class="opt" href="{home}#apps">{t['nav_apps']}</a>
<a class="opt" href="{home}#promises">{t['nav_promises']}</a>
<a class="opt" href="{home}#faq">{t['nav_faq']}</a>
{switch}
</nav>
</div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
<div class="wrap">
<span>© {YEAR} Tefter · {t['foot_note']}</span>
<nav>
<a href="{t['prefix']}/mera/">Mera</a>
<a href="/mera/privacy/">{t['foot_privacy']}</a>
<a href="mailto:{EMAIL}">{EMAIL}</a>
</nav>
</div>
</footer>
</body>
</html>
"""


def app_card(lang, key, color):
    t = T[lang]
    name = key.capitalize()
    desc = t["apps"][key]
    if key == "mera":
        return (
            f'<a class="card app" href="{t["prefix"]}/mera/">'
            f'<span class="app-icon"><img src="/assets/mera-256.png" alt="" width="52" height="52"></span>'
            f'<div><h4>{name}</h4><p>{desc}</p><span class="pill soon">{t["soon"]}</span></div></a>'
        )
    return (
        f'<div class="card app"><span class="app-icon" style="background:{color}" aria-hidden="true">{name[0]}</span>'
        f'<div><h4>{name}</h4><p>{desc}</p><span class="pill">{t["wip"]}</span></div></div>'
    )


def home(lang):
    t = T[lang]
    promises = "".join(
        f'<div class="card">{icon(i)}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["promises"]
    )
    groups = ""
    for g in ("body", "mind", "home"):
        title, sub = t["groups"][g]
        cards = "".join(app_card(lang, k, c) for gg, k, c in APPS if gg == g)
        groups += f'<div class="group"><div class="group-title"><h3>{title}</h3><span>{sub}</span></div><div class="grid">{cards}</div></div>'
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    story = "".join(f"<p>{p}</p>" for p in t["story_p"])
    legend = "".join(f'<i style="background:var(--h{n})"></i>' for n in range(5))
    body = f"""
<div class="hero">
<div class="wrap">
<div>
<p class="eyebrow">{t['eyebrow']}</p>
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
<div class="actions">
<a class="btn btn-primary" href="{t['prefix']}/mera/">{t['cta1']} →</a>
<a class="btn btn-ghost" href="#apps">{t['cta2']}</a>
</div>
</div>
<div class="ledger">
<div class="ledger-head"><strong>Mera</strong><span>{t['ledger_span']}</span></div>
{heatmap()}
<div class="legend"><span>{t['legend_lo']}</span>{legend}<span>{t['legend_hi']}</span></div>
</div>
</div>
</div>

<section class="band" id="story">
<div class="wrap story">
<div><h2>{t['story_h']}</h2></div>
<div>
<blockquote>{t['story_quote']}</blockquote>
<div style="margin-top:1.4rem">{story}</div>
</div>
</div>
</section>

<section id="promises">
<div class="wrap">
<div class="section-head"><h2>{t['promises_h']}</h2><p>{t['promises_lead']}</p></div>
<div class="grid">{promises}</div>
</div>
</section>

<section class="band" id="apps">
<div class="wrap">
<div class="section-head"><h2>{t['apps_h']}</h2><p>{t['apps_lead']}</p></div>
{groups}
</div>
</section>

<section id="faq">
<div class="wrap narrow faq">
<h2>{t['faq_h']}</h2>
{faq}
</div>
</section>
"""
    path = t["prefix"] + "/"
    alt = T[t["other"]]["prefix"] + "/"
    return page(lang, path, t["home_title"], t["home_desc"], body, alt)


def mera(lang):
    t = T[lang]
    feats = "".join(f"<li><strong>{h}</strong><span>{p}</span></li>" for h, p in t["mera_features"])
    data = "".join(f"<li><strong>{h}</strong><span>{p}</span></li>" for h, p in t["mera_data"])
    langs = "".join(f"<li>{l}</li>" for l in LANGUAGES)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["support_faq"])
    body = f"""
<div class="hero">
<div class="wrap narrow">
<p class="crumbs"><a href="{t['prefix']}/">Tefter</a> / Mera</p>
<div class="app-hero">
<img src="/assets/mera-256.png" alt="" width="96" height="96">
<div><h1>Mera</h1><div class="sub">{t['mera_sub']}</div></div>
</div>
<p class="lead" style="margin-top:1.5rem">{t['mera_lead']}</p>
<p><span class="pill soon">{t['mera_status']}</span> <span class="pill">{t['mera_free']}</span></p>
</div>
</div>

<section class="band">
<div class="wrap narrow">
<h2>{t['mera_features_h']}</h2>
<ul class="features">{feats}</ul>
</div>
</section>

<section>
<div class="wrap narrow">
<h2>{t['mera_data_h']}</h2>
<ul class="features">{data}</ul>
<p style="margin-top:1.2rem"><a href="/mera/privacy/">{t['mera_privacy_link']} →</a></p>
<h2 style="margin-top:2.5rem">{t['mera_langs_h']}</h2>
<ul class="langs">{langs}</ul>
<p class="note" style="margin-top:2rem">{t['mera_note']}</p>
</div>
</section>

<section class="band" id="support">
<div class="wrap narrow faq">
<h2>{t['support_h']}</h2>
<p>{t['support_p']}</p>
{faq}
</div>
</section>
"""
    path = t["prefix"] + "/mera/"
    alt = T[t["other"]]["prefix"] + "/mera/"
    return page(lang, path, t["mera_title"], t["mera_desc"], body, alt)


def privacy():
    body = (ROOT / "privacy-body.html").read_text(encoding="utf-8")
    body = body.replace("{EMAIL}", EMAIL)
    wrapped = f'<section><div class="wrap narrow doc">{body}</div></section>'
    return page(
        "en",
        "/mera/privacy/",
        "Mera — Privacy policy / Politika privatnosti",
        "Mera does not collect, transmit or share any data. Everything you enter stays on your device.",
        wrapped,
    )


def not_found():
    en, sr = T["en"], T["sr"]
    body = f"""
<section>
<div class="wrap narrow center" style="padding:3rem 0">
<h1>{en['nf_h']}</h1>
<p class="lead" style="margin:0 auto 1.5rem">{en['nf_p']}</p>
<p><a class="btn btn-primary" href="/">{en['nf_home']}</a></p>
<p lang="sr-Latn" style="margin-top:2.5rem;color:var(--muted)">{sr['nf_h']} <a href="/sr/">{sr['nf_home']}</a></p>
</div>
</section>
"""
    return page("en", "/404.html", en["nf_title"], en["nf_p"], body)


def write(rel, html):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8", newline="\n")


def images():
    from PIL import Image, ImageDraw

    src = Image.open(ROOT / "assets" / "mera.png").convert("RGBA")
    src.resize((256, 256), Image.LANCZOS).save(ROOT / "assets" / "mera-256.png", optimize=True)

    def tefter(size):
        s = size / 64
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)

        def r(x, y, w, h, rad, fill):
            d.rounded_rectangle([x * s, y * s, (x + w) * s, (y + h) * s], radius=rad * s, fill=fill)

        r(0, 0, 64, 64, 15, "#435334")
        r(13, 11, 40, 42, 6, "#FAF1E4")
        r(13, 11, 8, 42, 4, "#C9D9B4")
        for x, y, c in [
            (26, 19, "#C9D9B4"), (36, 19, "#9EB384"),
            (26, 29, "#6E8C52"), (36, 29, "#435334"),
            (26, 39, "#9EB384"), (36, 39, "#6E8C52"),
        ]:
            r(x, y, 7, 7, 1.6, c)
        return img

    big = tefter(1024)
    big.resize((512, 512), Image.LANCZOS).save(ROOT / "assets" / "tefter-512.png", optimize=True)
    big.resize((180, 180), Image.LANCZOS).save(ROOT / "assets" / "tefter-180.png", optimize=True)
    (ROOT / "assets" / "tefter.svg").write_text(
        LOGO.replace('<svg viewBox', '<svg xmlns="http://www.w3.org/2000/svg" viewBox').replace(' aria-hidden="true"', ""),
        encoding="utf-8",
    )


def main():
    images()
    write("index.html", home("en"))
    write("sr/index.html", home("sr"))
    write("mera/index.html", mera("en"))
    write("sr/mera/index.html", mera("sr"))
    write("mera/privacy/index.html", privacy())
    write("404.html", not_found())
    urls = ["/", "/sr/", "/mera/", "/sr/mera/", "/mera/privacy/"]
    write(
        "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls)
        + "</urlset>\n",
    )


if __name__ == "__main__":
    main()
