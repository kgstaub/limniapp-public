#!/usr/bin/env python3
"""Writes the page in every language: python3 tools/build.py"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://limni.app"
NAMES = {"en": "English", "de": "Deutsch", "fr": "Français", "it": "Italiano"}

T = {
"en": dict(
  title="Limni – water levels of Swiss lakes and rivers",
  h1="Know before the water rises.",
  now="now", alert_h="The water has reached your mark", alert_p="With Limni, you’d have known hours ago.",
  lead="Limni shows the current level of lakes and rivers across Switzerland, and warns you before they reach the mark that matters to you.",
  status="Now in beta testing", status2="Coming to the App Store for iPhone and Apple Watch.",
  station_alt="Lauerzersee in Limni: a staff gauge with the current level, 447.11 m, and the flood level above it",
  map_h="Every federal station on one map", map_p="More than 200 measuring stations report their water level every 10 minutes, and many also flow rate and water temperature. Pick the ones near you and see at a glance whether they are rising or falling.",
  map_alt="Map of Switzerland with measuring stations and a list of two monitored lakes",
  warn_h="Set your own flood level", warn_p="You know best when the water reaches your cellar, path or boat. Set that level, and Limni follows the trend and notifies you hours before the water is expected to get there. Add more alarms for rising or falling water.",
  warn_alt="Chart of the past week with the flood level as a red line, and the flood alarm switched on",
  also="Also in Limni", items=[("Weather and rain", "The MeteoSwiss forecast for each station, with the rain still to come."),
    ("30 days of history", "Charts for 24 hours, 7 days and 30 days."),
    ("Widgets and Apple Watch", "The level on your Home Screen, your wrist and your watch face."),
    ("Danger levels explained", "What the five official flood danger levels mean and what to do."),
    ("No account", "Nothing to sign up for. Install it and pick a lake."),
    ("Four languages", "English, German, French and Italian.")],
  src="Water data: Federal Office for the Environment (FOEN). Weather data: MeteoSwiss. Limni is not an official app of either office.",
  warn="Projections are calculated from past readings and may be wrong. In an emergency, always follow the instructions of the authorities."),
"de": dict(
  title="Limni – Pegelstände von Schweizer Seen und Flüssen",
  h1="Wissen, bevor das Wasser steigt.",
  now="jetzt", alert_h="Das Wasser hat deine Marke erreicht", alert_p="Mit Limni hättest du es schon vor Stunden gewusst.",
  lead="Limni zeigt den aktuellen Pegel von Seen und Flüssen in der ganzen Schweiz und warnt dich, bevor sie die Marke erreichen, die für dich zählt.",
  status="Jetzt im Betatest", status2="Bald im App Store für iPhone und Apple Watch.",
  station_alt="Lauerzersee in Limni: Pegellatte mit dem aktuellen Stand von 447.11 m und der Hochwassergrenze darüber",
  map_h="Alle Messstationen des Bundes auf einer Karte", map_p="Über 200 Messstationen melden alle 10 Minuten ihren Pegel, viele auch Abfluss und Wassertemperatur. Wähle die Stationen in deiner Nähe und sieh sofort, ob das Wasser steigt oder fällt.",
  map_alt="Karte der Schweiz mit Messstationen und einer Liste mit zwei beobachteten Seen",
  warn_h="Leg deine eigene Hochwassergrenze fest", warn_p="Du weisst am besten, wann das Wasser deinen Keller, deinen Weg oder dein Boot erreicht. Gib diesen Pegel ein: Limni verfolgt die Tendenz und benachrichtigt dich Stunden, bevor das Wasser voraussichtlich dort ist. Weitere Alarme für steigendes oder fallendes Wasser kannst du hinzufügen.",
  warn_alt="Verlauf der letzten Woche mit der Hochwassergrenze als roter Linie und eingeschaltetem Hochwasseralarm",
  also="Ausserdem in Limni", items=[("Wetter und Regen", "Die Prognose von MeteoSchweiz für jede Station, mit dem erwarteten Regen."),
    ("30 Tage Verlauf", "Diagramme für 24 Stunden, 7 Tage und 30 Tage."),
    ("Widgets und Apple Watch", "Der Pegel auf dem Home-Bildschirm, am Handgelenk und auf dem Zifferblatt."),
    ("Gefahrenstufen erklärt", "Was die fünf offiziellen Hochwasser-Gefahrenstufen bedeuten und was zu tun ist."),
    ("Kein Konto", "Keine Anmeldung nötig. Installieren und See auswählen."),
    ("Vier Sprachen", "Deutsch, Französisch, Italienisch und Englisch.")],
  src="Wasserdaten: Bundesamt für Umwelt (BAFU). Wetterdaten: MeteoSchweiz. Limni ist keine offizielle App dieser Ämter.",
  warn="Prognosen werden aus früheren Messwerten berechnet und können falsch sein. Befolge im Notfall immer die Anweisungen der Behörden."),
"fr": dict(
  title="Limni – niveaux des lacs et cours d’eau suisses",
  h1="Savoir avant que l’eau monte.",
  now="maintenant", alert_h="L’eau a atteint votre seuil", alert_p="Avec Limni, vous l’auriez su des heures plus tôt.",
  lead="Limni affiche le niveau actuel des lacs et des cours d’eau dans toute la Suisse et vous prévient avant qu’ils n’atteignent le seuil qui compte pour vous.",
  status="Actuellement en test bêta", status2="Bientôt sur l’App Store pour iPhone et Apple Watch.",
  station_alt="Le Lauerzersee dans Limni : échelle limnimétrique avec le niveau actuel de 447.11 m et le niveau de crue au-dessus",
  map_h="Toutes les stations fédérales sur une carte", map_p="Plus de 200 stations de mesure transmettent leur niveau toutes les 10 minutes, et beaucoup aussi le débit et la température de l’eau. Choisissez celles près de chez vous et voyez d’un coup d’œil si l’eau monte ou baisse.",
  map_alt="Carte de la Suisse avec les stations de mesure et une liste de deux lacs suivis",
  warn_h="Fixez votre propre niveau de crue", warn_p="Vous savez mieux que personne quand l’eau atteint votre cave, votre chemin ou votre bateau. Indiquez ce niveau : Limni suit la tendance et vous prévient des heures avant que l’eau ne l’atteigne selon la projection. Ajoutez d’autres alarmes pour une eau qui monte ou qui baisse.",
  warn_alt="Graphique de la semaine écoulée avec le niveau de crue en rouge et l’alarme de crue activée",
  also="Également dans Limni", items=[("Météo et pluie", "Les prévisions de MétéoSuisse pour chaque station, avec la pluie attendue."),
    ("30 jours d’historique", "Graphiques sur 24 heures, 7 jours et 30 jours."),
    ("Widgets et Apple Watch", "Le niveau sur l’écran d’accueil, au poignet et sur le cadran."),
    ("Les niveaux de danger expliqués", "Ce que signifient les cinq niveaux officiels de danger de crue et que faire."),
    ("Sans compte", "Aucune inscription. Installez l’app et choisissez un lac."),
    ("Quatre langues", "Français, allemand, italien et anglais.")],
  src="Données hydrologiques : Office fédéral de l’environnement (OFEV). Données météo : MétéoSuisse. Limni n’est pas une app officielle de ces offices.",
  warn="Les projections sont calculées à partir de mesures passées et peuvent être erronées. En cas d’urgence, suivez toujours les consignes des autorités."),
"it": dict(
  title="Limni – livelli di laghi e fiumi svizzeri",
  h1="Saperlo prima che l’acqua salga.",
  now="ora", alert_h="L’acqua ha raggiunto la tua soglia", alert_p="Con Limni l’avresti saputo ore prima.",
  lead="Limni mostra il livello attuale di laghi e fiumi in tutta la Svizzera e ti avvisa prima che raggiungano la soglia che conta per te.",
  status="Ora in fase di beta test", status2="Presto sull’App Store per iPhone e Apple Watch.",
  station_alt="Il Lauerzersee in Limni: asta idrometrica con il livello attuale di 447.11 m e il livello di piena più in alto",
  map_h="Tutte le stazioni federali su una mappa", map_p="Oltre 200 stazioni di misura comunicano il livello ogni 10 minuti, molte anche la portata e la temperatura dell’acqua. Scegli quelle vicino a te e vedi subito se l’acqua sale o scende.",
  map_alt="Mappa della Svizzera con le stazioni di misura e un elenco di due laghi monitorati",
  warn_h="Imposta il tuo livello di piena", warn_p="Sai meglio di chiunque altro quando l’acqua raggiunge la tua cantina, il tuo sentiero o la tua barca. Imposta quel livello: Limni segue la tendenza e ti avvisa ore prima che l’acqua lo raggiunga secondo la proiezione. Aggiungi altri allarmi per l’acqua che sale o scende.",
  warn_alt="Grafico dell’ultima settimana con il livello di piena in rosso e l’allarme di piena attivo",
  also="E inoltre", items=[("Meteo e pioggia", "Le previsioni di MeteoSvizzera per ogni stazione, con la pioggia attesa."),
    ("30 giorni di storico", "Grafici su 24 ore, 7 giorni e 30 giorni."),
    ("Widget e Apple Watch", "Il livello sulla schermata Home, al polso e sul quadrante."),
    ("Gradi di pericolo spiegati", "Cosa significano i cinque gradi ufficiali di pericolo di piena e cosa fare."),
    ("Nessun account", "Nessuna registrazione. Installa l’app e scegli un lago."),
    ("Quattro lingue", "Italiano, tedesco, francese e inglese.")],
  src="Dati idrologici: Ufficio federale dell’ambiente (UFAM). Dati meteo: MeteoSvizzera. Limni non è un’app ufficiale di questi uffici.",
  warn="Le proiezioni sono calcolate da misure passate e possono essere errate. In caso di emergenza, segui sempre le istruzioni delle autorità."),
}

def path(lang): return "/" if lang == "en" else f"/{lang}/"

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

def language_link(lang, is_current):
    current = ' aria-current="page"' if is_current else ''
    return f'<a href="{path(lang)}" lang="{lang}" hreflang="{lang}" aria-label="{NAMES[lang]}"{current}>{lang.upper()}</a>'

def page(lang):
    t = T[lang]; e = escape
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{path(l)}">' for l in T)
    langs = "".join(language_link(l, l == lang) for l in T)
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
<section class="wrap also">
<h2>{e(t["also"])}</h2>
<dl>
{items}
</dl>
</section>
<footer class="wrap">
<p>{e(t["src"])}</p>
<p>{e(t["warn"])}</p>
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
    out.write_text(page(lang), encoding="utf-8")
