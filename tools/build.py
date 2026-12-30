#!/usr/bin/env python3
"""Writes the page in every language: python3 tools/build.py"""
import re
from html import escape
from pathlib import Path

from legal import ADDRESS, APPLE_EULA, APPLE_NAME, COUNTRY, LEGAL, LINKS, MAIL, PRIVACY_UPDATED, UPDATED

TESTFLIGHT = "https://testflight.apple.com/join/Z7G76zCe"
ROOT = Path(__file__).resolve().parent.parent
SITE = "https://limni.app"
NAMES = {"en": "English", "de": "Deutsch", "fr": "Français", "it": "Italiano"}

T = {
"en": dict(
  title="Limni – water levels of Swiss lakes and rivers",
  h1="Know before the water rises.",
  now="now", alert_h="The water has reached your mark", alert_p="With Limni, you’d have known hours ago.",
  lead="Limni shows the current level of lakes and rivers across Switzerland, and warns you before they reach the mark that matters to you.",
  status="Now in beta testing", status2="Coming to the App Store for iPhone, iPad and Apple Watch.",
  station_alt="Lauerzersee in Limni: a staff gauge with the current level, 447.11 m, and the flood level above it",
  map_h="Every federal station on one map", map_p="More than 200 measuring stations report their water level every 10 minutes, and many also flow rate and water temperature. Pick the ones near you and see at a glance whether they are rising or falling.",
  map_alt="Map of Switzerland with measuring stations and Lauerzersee in the list of monitored lakes",
  warn_h="Set your own flood level", warn_p="You know best when the water reaches your cellar, path or boat. Set that level, and Limni follows the trend and notifies you hours before the water is expected to get there. Add more alarms for rising or falling water.",
  warn_alt="Chart of the past week with the flood level as a red line, and the flood alarm switched on",
  all_h="On your phone, unfolded and on your wrist", all_p="iPhone Duo shows the level, weather and history of a lake side by side. On Apple Watch, you see how far it is to your flood level without taking out your phone.",
  all_alt="Limni on an open iPhone Duo, an iPhone 18 Pro and an Apple Watch, showing Lauerzersee at 447.11 m",
  w_h='The level on your Home Screen',
  w_p='Put a lake or river on your Home Screen and see its level without opening Limni. The small widget shows how full the lake is and where your flood level lies, the wide one the past 7 days. Another widget lists several lakes and rivers.',
  w_alt='Home Screen with two Limni widgets for Lauerzersee: a wide one with the chart and a small one with the water level',
  b_cta='Join the beta',
  b_h='Try Limni before everyone else',
  b_p='Limni is free during the beta. You install it with TestFlight, Apple’s app for beta versions. Open the link on your iPhone or iPad.',
  b_note='Questions or feedback? Write to {mail}. How we handle data in the beta is in the {privacy}.',
  privacy='privacy policy',
  marks="Apple Watch, iPad, iPadOS, iPhone, TestFlight and watchOS are trademarks of Apple Inc., registered in the U.S. and other countries. iPhone Duo is a trademark of Apple Inc. App Store is a service mark of Apple Inc.",
  works="Limni works on", later="{} or later",
  badge="Limni service status",
  also="Also in Limni", items=[("Weather and rain", "The MeteoSwiss forecast for each station, with the rain still to come."),
    ("30 days of history", "Charts for 24 hours, 7 days and 30 days."),
    ("On the watch face", "The level as a complication, without opening the app."),
    ("Danger levels explained", "What the five official flood danger levels mean and what to do."),
    ("No account", "Nothing to sign up for. Install it and pick a lake."),
    ("Four languages", "English, German, French and Italian.")],
  src="Water data: Federal Office for the Environment (FOEN). Weather data: MeteoSwiss. Calculated lake temperatures: Alplakes, Eawag (CC BY 4.0). Limni is not an official app of any of them.",
  warn="Projections are calculated from past readings and may be wrong. In an emergency, always follow the instructions of the authorities."),
"de": dict(
  title="Limni – Pegelstände von Schweizer Seen und Flüssen",
  h1="Wissen, bevor das Wasser steigt.",
  now="jetzt", alert_h="Das Wasser hat deine Marke erreicht", alert_p="Mit Limni hättest du es schon vor Stunden gewusst.",
  lead="Limni zeigt den aktuellen Pegel von Seen und Flüssen in der ganzen Schweiz und warnt dich, bevor sie die Marke erreichen, die für dich zählt.",
  status="Jetzt im Betatest", status2="Bald im App Store für iPhone, iPad und Apple Watch.",
  station_alt="Lauerzersee in Limni: Pegellatte mit dem aktuellen Stand von 447.11 m und der Hochwassergrenze darüber",
  map_h="Alle Messstationen des Bundes auf einer Karte", map_p="Über 200 Messstationen melden alle 10 Minuten ihren Pegel, viele auch Abfluss und Wassertemperatur. Wähle die Stationen in deiner Nähe und sieh sofort, ob das Wasser steigt oder fällt.",
  map_alt="Karte der Schweiz mit Messstationen und dem Lauerzersee in der Liste der beobachteten Gewässer",
  warn_h="Leg deine eigene Hochwassergrenze fest", warn_p="Du weisst am besten, wann das Wasser deinen Keller, deinen Weg oder dein Boot erreicht. Gib diesen Pegel ein: Limni verfolgt die Tendenz und benachrichtigt dich Stunden, bevor das Wasser voraussichtlich dort ist. Weitere Alarme für steigendes oder fallendes Wasser kannst du hinzufügen.",
  warn_alt="Verlauf der letzten Woche mit der Hochwassergrenze als roter Linie und eingeschaltetem Hochwasseralarm",
  all_h="Auf dem iPhone, aufgeklappt und am Handgelenk", all_p="Das iPhone Duo zeigt Pegel, Wetter und Verlauf eines Sees nebeneinander. Auf der Apple Watch siehst du, wie weit es noch bis zu deiner Hochwassergrenze ist, ohne das iPhone hervorzuholen.",
  all_alt="Limni auf einem offenen iPhone Duo, einem iPhone 18 Pro und einer Apple Watch mit dem Lauerzersee bei 447.11 m",
  w_h='Der Pegel auf dem Home-Bildschirm',
  w_p='Leg einen See oder Fluss auf den Home-Bildschirm und sieh den Pegel, ohne Limni zu öffnen. Das kleine Widget zeigt den Wasserstand und deine Hochwassergrenze, das breite den Verlauf der letzten 7 Tage. Ein weiteres Widget listet mehrere Gewässer auf.',
  w_alt='Home-Bildschirm mit zwei Limni-Widgets für den Lauerzersee: ein breites mit dem Verlauf und ein kleines mit dem Wasserstand',
  b_cta='Beta testen',
  b_h='Teste Limni vor allen anderen',
  b_p='Während der Beta ist Limni kostenlos. Du installierst es mit TestFlight, Apples App für Betaversionen. Öffne den Link auf deinem iPhone oder iPad.',
  b_note='Fragen oder Feedback? Schreib an {mail}. Wie wir in der Beta mit Daten umgehen, steht in der {privacy}.',
  privacy='Datenschutzerklärung',
  marks="Apple Watch, iPad, iPadOS, iPhone, TestFlight und watchOS sind Marken von Apple Inc., eingetragen in den USA und anderen Ländern. iPhone Duo ist eine Marke von Apple Inc. App Store ist eine Dienstleistungsmarke von Apple Inc.",
  works="Limni läuft auf", later="{} oder neuer",
  badge="Status des Limni-Dienstes",
  also="Ausserdem in Limni", items=[("Wetter und Regen", "Die Prognose von MeteoSchweiz für jede Station, mit dem erwarteten Regen."),
    ("30 Tage Verlauf", "Diagramme für 24 Stunden, 7 Tage und 30 Tage."),
    ("Auf dem Zifferblatt", "Der Pegel als Komplikation, ohne die App zu öffnen."),
    ("Gefahrenstufen erklärt", "Was die fünf offiziellen Hochwasser-Gefahrenstufen bedeuten und was zu tun ist."),
    ("Kein Konto", "Keine Anmeldung nötig. Installieren und See auswählen."),
    ("Vier Sprachen", "Deutsch, Französisch, Italienisch und Englisch.")],
  src="Wasserdaten: Bundesamt für Umwelt (BAFU). Wetterdaten: MeteoSchweiz. Berechnete Seetemperaturen: Alplakes, Eawag (CC BY 4.0). Limni ist keine offizielle App dieser Stellen.",
  warn="Prognosen werden aus früheren Messwerten berechnet und können falsch sein. Befolge im Notfall immer die Anweisungen der Behörden."),
"fr": dict(
  title="Limni – niveaux des lacs et cours d’eau suisses",
  h1="Savoir avant que l’eau monte.",
  now="maintenant", alert_h="L’eau a atteint votre seuil", alert_p="Avec Limni, vous l’auriez su des heures plus tôt.",
  lead="Limni affiche le niveau actuel des lacs et des cours d’eau dans toute la Suisse et vous prévient avant qu’ils n’atteignent le seuil qui compte pour vous.",
  status="Actuellement en test bêta", status2="Bientôt sur l’App Store pour iPhone, iPad et Apple Watch.",
  station_alt="Le Lauerzersee dans Limni : échelle limnimétrique avec le niveau actuel de 447.11 m et le niveau de crue au-dessus",
  map_h="Toutes les stations fédérales sur une carte", map_p="Plus de 200 stations de mesure transmettent leur niveau toutes les 10 minutes, et beaucoup aussi le débit et la température de l’eau. Choisissez celles près de chez vous et voyez d’un coup d’œil si l’eau monte ou baisse.",
  map_alt="Carte de la Suisse avec les stations de mesure et le Lauerzersee dans la liste des plans d’eau suivis",
  warn_h="Fixez votre propre niveau de crue", warn_p="Vous savez mieux que personne quand l’eau atteint votre cave, votre chemin ou votre bateau. Indiquez ce niveau : Limni suit la tendance et vous prévient des heures avant que l’eau ne l’atteigne selon la projection. Ajoutez d’autres alarmes pour une eau qui monte ou qui baisse.",
  warn_alt="Graphique de la semaine écoulée avec le niveau de crue en rouge et l’alarme de crue activée",
  all_h="Sur l’iPhone, déplié et au poignet", all_p="L’iPhone Duo affiche côte à côte le niveau, la météo et l’historique d’un lac. Sur l’Apple Watch, vous voyez la marge restante avant votre niveau de crue sans sortir votre iPhone.",
  all_alt="Limni sur un iPhone Duo ouvert, un iPhone 18 Pro et une Apple Watch, avec le Lauerzersee à 447.11 m",
  w_h='Le niveau sur l’écran d’accueil',
  w_p='Placez un lac ou un cours d’eau sur l’écran d’accueil et voyez son niveau sans ouvrir Limni. Le petit widget montre le niveau de l’eau et votre niveau de crue, le grand les 7 derniers jours. Un autre widget liste plusieurs plans d’eau.',
  w_alt='Écran d’accueil avec deux widgets Limni pour le Lauerzersee : un large avec le graphique et un petit avec le niveau de l’eau',
  b_cta='Tester la bêta',
  b_h='Essayez Limni avant tout le monde',
  b_p='Limni est gratuite pendant la bêta. Vous l’installez avec TestFlight, l’app d’Apple pour les versions bêta. Ouvrez le lien sur votre iPhone ou iPad.',
  b_note='Des questions ou des remarques ? Écrivez à {mail}. Le traitement des données pendant la bêta est décrit dans la {privacy}.',
  privacy='politique de confidentialité',
  marks="Apple Watch, iPad, iPadOS, iPhone, TestFlight et watchOS sont des marques d’Apple Inc., déposées aux États-Unis et dans d’autres pays. iPhone Duo est une marque d’Apple Inc. App Store est une marque de service d’Apple Inc.",
  works="Appareils compatibles avec Limni", later="{} ou version ultérieure",
  badge="État du service Limni",
  also="Également dans Limni", items=[("Météo et pluie", "Les prévisions de MétéoSuisse pour chaque station, avec la pluie attendue."),
    ("30 jours d’historique", "Graphiques sur 24 heures, 7 jours et 30 jours."),
    ("Sur le cadran", "Le niveau en complication, sans ouvrir l’app."),
    ("Les niveaux de danger expliqués", "Ce que signifient les cinq niveaux officiels de danger de crue et que faire."),
    ("Sans compte", "Aucune inscription. Installez l’app et choisissez un lac."),
    ("Quatre langues", "Français, allemand, italien et anglais.")],
  src="Données hydrologiques : Office fédéral de l’environnement (OFEV). Données météo : MétéoSuisse. Températures calculées des lacs : Alplakes, Eawag (CC BY 4.0). Limni n’est pas une app officielle de ces organismes.",
  warn="Les projections sont calculées à partir de mesures passées et peuvent être erronées. En cas d’urgence, suivez toujours les consignes des autorités."),
"it": dict(
  title="Limni – livelli di laghi e fiumi svizzeri",
  h1="Saperlo prima che l’acqua salga.",
  now="ora", alert_h="L’acqua ha raggiunto la tua soglia", alert_p="Con Limni l’avresti saputo ore prima.",
  lead="Limni mostra il livello attuale di laghi e fiumi in tutta la Svizzera e ti avvisa prima che raggiungano la soglia che conta per te.",
  status="Ora in fase di beta test", status2="Presto sull’App Store per iPhone, iPad e Apple Watch.",
  station_alt="Il Lauerzersee in Limni: asta idrometrica con il livello attuale di 447.11 m e il livello di piena più in alto",
  map_h="Tutte le stazioni federali su una mappa", map_p="Oltre 200 stazioni di misura comunicano il livello ogni 10 minuti, molte anche la portata e la temperatura dell’acqua. Scegli quelle vicino a te e vedi subito se l’acqua sale o scende.",
  map_alt="Mappa della Svizzera con le stazioni di misura e il Lauerzersee nell’elenco degli specchi d’acqua monitorati",
  warn_h="Imposta il tuo livello di piena", warn_p="Sai meglio di chiunque altro quando l’acqua raggiunge la tua cantina, il tuo sentiero o la tua barca. Imposta quel livello: Limni segue la tendenza e ti avvisa ore prima che l’acqua lo raggiunga secondo la proiezione. Aggiungi altri allarmi per l’acqua che sale o scende.",
  warn_alt="Grafico dell’ultima settimana con il livello di piena in rosso e l’allarme di piena attivo",
  all_h="Su iPhone, aperto e al polso", all_p="iPhone Duo mostra fianco a fianco livello, meteo e storico di un lago. Su Apple Watch vedi quanto manca al tuo livello di piena senza prendere l’iPhone.",
  all_alt="Limni su un iPhone Duo aperto, un iPhone 18 Pro e un Apple Watch, con il Lauerzersee a 447.11 m",
  w_h='Il livello sulla schermata Home',
  w_p='Metti un lago o un fiume sulla schermata Home e vedi il livello senza aprire Limni. Il widget piccolo mostra il livello dell’acqua e il tuo livello di piena, quello largo gli ultimi 7 giorni. Un altro widget elenca più specchi d’acqua.',
  w_alt='Schermata Home con due widget Limni per il Lauerzersee: uno largo con il grafico e uno piccolo con il livello dell’acqua',
  b_cta='Prova la beta',
  b_h='Prova Limni prima di tutti',
  b_p='Durante la beta Limni è gratuita. La installi con TestFlight, l’app di Apple per le versioni beta. Apri il link sul tuo iPhone o iPad.',
  b_note='Domande o commenti? Scrivi a {mail}. Come trattiamo i dati nella beta è spiegato nell’{privacy}.',
  privacy='informativa sulla privacy',
  marks="Apple Watch, iPad, iPadOS, iPhone, TestFlight e watchOS sono marchi di Apple Inc., registrati negli Stati Uniti e in altri Paesi. iPhone Duo è un marchio di Apple Inc. App Store è un marchio di servizio di Apple Inc.",
  works="Dispositivi compatibili con Limni", later="{} o versioni successive",
  badge="Stato del servizio Limni",
  also="E inoltre", items=[("Meteo e pioggia", "Le previsioni di MeteoSvizzera per ogni stazione, con la pioggia attesa."),
    ("30 giorni di storico", "Grafici su 24 ore, 7 giorni e 30 giorni."),
    ("Sul quadrante", "Il livello come complicazione, senza aprire l’app."),
    ("Gradi di pericolo spiegati", "Cosa significano i cinque gradi ufficiali di pericolo di piena e cosa fare."),
    ("Nessun account", "Nessuna registrazione. Installa l’app e scegli un lago."),
    ("Quattro lingue", "Italiano, tedesco, francese e inglese.")],
  src="Dati idrologici: Ufficio federale dell’ambiente (UFAM). Dati meteo: MeteoSvizzera. Temperature calcolate dei laghi: Alplakes, Eawag (CC BY 4.0). Limni non è un’app ufficiale di questi enti.",
  warn="Le proiezioni sono calcolate da misure passate e possono essere errate. In caso di emergenza, segui sempre le istruzioni delle autorità."),
}

def path(lang, slug=""):
    return ("/" if lang == "en" else f"/{lang}/") + (f"{slug}/" if slug else "")

# Live status from Phare. The only thing the site loads from elsewhere.
STATUS = ("https://status.limni.app/embed-badges/live-status?align=start&background-light=f2f0e3&text-light=2e2e2e"
          "&background-dark=2e2e2e&text-dark=f2f0e3")

def wave(cls, d):
    # The path repeats after 1440, so moving it by half its width loops.
    return (f'<svg class="{cls}" viewBox="0 0 2880 190" preserveAspectRatio="none" aria-hidden="true">'
            f'<path d="{d}"/></svg>')

BACK = "M0 60C240 10 480 10 720 60S1200 110 1440 60 1920 10 2160 60 2640 110 2880 60V190H0Z"
FRONT = "M0 80C240 125 480 125 720 80S1200 35 1440 80 1920 125 2160 80 2640 35 2880 80V190H0Z"

def phone(kind, lang, alt, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<div class="phone"><picture>'
            f'<source srcset="/assets/{kind}-{lang}-dark.webp" media="(prefers-color-scheme: dark)">'
            f'<img src="/assets/{kind}-{lang}.webp" width="760" height="1652" alt="{escape(alt)}" {load}>'
            f'</picture></div>')

# Own symbols, all at the same scale. Not Apple's compatibility icons.
SYMBOLS = {
    "iPhone": ("iOS 26", '<svg viewBox="0 0 56 100" aria-hidden="true"><rect x="5" y="4" width="46" height="92" rx="11"/><path d="M24 14h8"/></svg>'),
    "iPhone Duo": ("iOS 27.1", '<svg viewBox="0 0 114 100" aria-hidden="true"><rect x="5" y="22" width="104" height="74" rx="11"/><path d="M57 24v70" stroke-width="3" stroke-dasharray="1 8"/></svg>'),
    "iPad": ("iPadOS 26", '<svg viewBox="0 0 86 100" aria-hidden="true"><rect x="5" y="4" width="76" height="92" rx="9"/><path d="M34 88h18" stroke-width="3"/></svg>'),
    "Apple Watch": ("watchOS 26", '<svg viewBox="0 0 56 100" aria-hidden="true"><path d="M17 54l3-14h16l3 14M17 82l3 14h16l3-14"/><rect x="11" y="50" width="34" height="37" rx="10"/></svg>'),
}

def works(t):
    return "\n".join(f'<li>{svg}<div><strong>{name}</strong>{escape(t["later"].format(system))}</div></li>'
                     for name, (system, svg) in SYMBOLS.items())

def language_link(lang, is_current, slug=""):
    current = ' aria-current="page"' if is_current else ''
    return f'<a href="{path(lang, slug)}" lang="{lang}" hreflang="{lang}" aria-label="{NAMES[lang]}"{current}>{lang.upper()}</a>'

def screen(kind, lang, width, height):
    dark = "" if kind == "watch" else f'<source srcset="/assets/{kind}-{lang}-dark.webp" media="(prefers-color-scheme: dark)">'
    name = {"duo": "duo", "list": "iphone", "watch": "watch"}[kind]
    return (f'<div class="device {name}"><picture>{dark}<img src="/assets/{kind}-{lang}.webp" '
            f'width="{width}" height="{height}" alt="" loading="lazy"></picture></div>')

# The icons are Font Awesome files in tools/icons, written into the pages so that nothing loads from elsewhere.
def icon_svg(name):
    svg = (Path(__file__).parent / "icons" / f"{name}.svg").read_text().strip()
    return svg.replace("<svg ", '<svg height="1em" aria-hidden="true" ', 1)


SOCIAL = ' <span class="socials">' + "".join(f'<a class="social" rel="me noopener" href="{url}" aria-label="{name}">{icon_svg(icon)}</a>' for name, icon, url in (
    ("Bluesky", "bluesky", "https://bsky.app/profile/limniapp.bsky.social"), ("X", "x-twitter", "https://x.com/limniapp"))) + "</span>"

def new_tab(html):
    """Links that leave limni.app open in a new tab."""
    def change(match):
        tag = match[0] if " rel=" in match[0] else match[0][:-1] + ' rel="noopener">'
        return tag[:-1] + ' target="_blank">'
    return re.sub(r'<a [^>]*href="https?://[^>]*>', change, html)

def legal_links(lang):
    return " ".join(f'<a href="{path(lang, slug)}">{escape(name)}</a>' for slug, name in zip(LEGAL, LINKS[lang]))

def legal_page(slug, lang):
    title, sections = LEGAL[slug][lang]
    mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
    apple = f'<a href="{APPLE_EULA}">{APPLE_NAME[lang]}</a>'
    alplakes = '<a href="https://www.alplakes.eawag.ch">Alplakes</a>'
    cc = f'<a href="https://creativecommons.org/licenses/by/4.0/{"" if lang == "en" else "deed." + lang}">CC BY 4.0</a>'
    address = "<br>".join(escape(line) for line in ADDRESS + [COUNTRY[lang]])
    body = "\n".join(f"<h2>{escape(h)}</h2>\n" + "\n".join(
        f"<p>{escape(t).replace('{mail}', mail).replace('{apple}', apple).replace('{address}', address).replace('{alplakes}', alplakes).replace('{cc}', cc)}</p>" for t in texts) for h, texts in sections)
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{path(l, slug)}">' for l in T)
    langs = "".join(language_link(l, l == lang, slug) for l in T)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} – Limni</title>
<link rel="canonical" href="{SITE}{path(lang, slug)}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}{path("en", slug)}">
<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body class="legal">
<header class="wrap">
<a class="brand" href="{path(lang)}" aria-label="Limni"><img src="/assets/icon.webp" width="40" height="40" alt=""><span>Limni</span></a>
<nav class="langs" aria-label="Language">{langs}</nav>
</header>
<main class="wrap">
<h1>{escape(title)}</h1>
<p>{(PRIVACY_UPDATED if slug == "privacy" else UPDATED)[lang]}</p>
{body}
</main>
<footer class="wrap"><nav class="links">{legal_links(lang)}{SOCIAL}</nav></footer>
</body>
</html>
'''

def page(lang):
    t = T[lang]; e = escape
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{path(l)}">' for l in T)
    langs = "".join(language_link(l, l == lang) for l in T)
    note = e(t["b_note"]).replace("{mail}", f'<a href="mailto:{MAIL}">{MAIL}</a>').replace("{privacy}", f'<a href="{path(lang, "privacy")}">{e(t["privacy"])}</a>')
    items = "\n".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in t["items"])
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["lead"])}">
<link rel="canonical" href="{SITE}{path(lang)}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["lead"])}">
<meta property="og:url" content="{SITE}{path(lang)}">
<meta property="og:image" content="{SITE}/assets/share-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f7fdfe" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b1b22" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<div class="above">
<div class="gauge" aria-hidden="true"><div class="mark"></div></div>
<header class="wrap">
<a class="brand" href="{path(lang)}" aria-label="Limni"><img src="/assets/icon.webp" width="40" height="40" alt=""><span>Limni</span></a>
<nav class="langs" aria-label="Language">{langs}</nav>
</header>
<main class="wrap hero">
<div>
<h1>{e(t["h1"])}</h1>
<p class="lead">{e(t["lead"])}</p>
<p class="status">{e(t["status"])}<span>{e(t["status2"])}</span></p>
<a class="button" href="{TESTFLIGHT}">{e(t["b_cta"])}</a>
</div>
{phone("station", lang, t["station_alt"], True)}
</main>
</div>
<div class="tide" aria-hidden="true">
<div class="surface">{wave("back", BACK)}{wave("front", FRONT)}</div>
<div class="depth"></div>
</div>
<div class="below">
<section class="wrap feature">
<div><h2>{e(t["map_h"])}</h2><p>{e(t["map_p"])}</p></div>
{phone("list", lang, t["map_alt"])}
</section>
<section class="wrap feature flip">
<div><h2>{e(t["warn_h"])}</h2><p>{e(t["warn_p"])}</p></div>
{phone("chart", lang, t["warn_alt"])}
</section>
<section class="wrap feature">
<div><h2>{e(t["w_h"])}</h2><p>{e(t["w_p"])}</p></div>
{phone("widgets", lang, t["w_alt"])}
</section>
<section class="wrap everywhere">
<h2>{e(t["all_h"])}</h2>
<p>{e(t["all_p"])}</p>
<div class="devices" role="img" aria-label="{e(t["all_alt"])}">
{screen("duo", lang, 1500, 1056)}
{screen("list", lang, 760, 1652)}
{screen("watch", lang, 416, 496)}
</div>
</section>
<section class="wrap also">
<h2>{e(t["also"])}</h2>
<dl>
{items}
</dl>
</section>
<section class="wrap beta" id="beta">
<h2>{e(t["b_h"])}</h2>
<p>{e(t["b_p"])}</p>
<ul class="works" aria-label="{e(t["works"])}">
{works(t)}
</ul>
<a class="button" href="{TESTFLIGHT}">{e(t["b_cta"])}</a>
<p class="note">{note}</p>
</section>
<footer class="wrap">
<p>{e(t["src"])}</p>
<p>{e(t["warn"])}</p>
<p>{e(t["marks"])}</p>
<nav class="links">{legal_links(lang)}{SOCIAL}</nav>
<iframe class="badge" src="{e(STATUS)}" title="{e(t["badge"])}" width="190" height="30" loading="lazy" frameborder="0" scrolling="no" style="color-scheme: light dark;"></iframe>
</footer>
</div>
<div class="alert" aria-hidden="true">
<img src="/assets/icon.webp" width="44" height="44" alt="">
<div><small>{e(t["now"])}</small><strong>{e(t["alert_h"])}</strong>{e(t["alert_p"])}</div>
</div>
<script src="/assets/flood.js"></script>
</body>
</html>
'''

for lang in T:
    out = ROOT / path(lang).strip("/") / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(new_tab(page(lang)), encoding="utf-8")
    for slug in LEGAL:
        out = ROOT / path(lang, slug).strip("/") / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(new_tab(legal_page(slug, lang)), encoding="utf-8")
