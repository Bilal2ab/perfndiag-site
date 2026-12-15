#!/usr/bin/env python3
"""Génère le site statique Perf&Diag dans ../site/.
Modifier les infos de contact ci-dessous puis relancer :  python3 build.py
"""
import json, os, urllib.parse

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")

# ---------- INFOS À COMPLÉTER ----------
SITE_URL = "https://www.perfetdiag.fr"          # nom de domaine à confirmer
PHONE_DISPLAY = "06 XX XX XX XX"                 # numéro à fournir
PHONE_INTL = "+33600000000"                      # même numéro au format international
WHATSAPP = "33600000000"                         # même numéro sans le +
EMAIL = "contact@perfetdiag.fr"                  # e-mail à fournir
ADDRESS = "Ajaccio"                              # adresse de l'atelier à fournir
POSTCODE = "20000"
HOURS = "Du lundi au samedi, sur rendez-vous"    # horaires à confirmer
MAPS = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote("Perf&Diag Ajaccio")
FACEBOOK = ""                                    # liens réseaux à fournir
INSTAGRAM = ""
# ----------------------------------------

WA_TEXT = urllib.parse.quote("Bonjour Perf&Diag, j'ai besoin d'un renseignement pour mon véhicule : ")
WA = f"https://wa.me/{WHATSAPP}?text={WA_TEXT}"
TEL = f"tel:{PHONE_INTL}"

I = {  # icônes SVG (trait)
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "wa": '<path d="M3 21l1.7-5A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 9c0 3 3 6 6 6l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2z"/>',
 "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h7"/>',
 "diag": '<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M7 13l2.5-3 2.5 2 2.5-4 2.5 3M8 21h8M12 17v4"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="1"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13 6l-2 12"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M14 9l2 2"/>',
 "warn": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/>',
 "drop": '<path d="M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11z"/><path d="M9 15a3 3 0 0 0 3 3"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "radio": '<rect x="3" y="7" width="18" height="12" rx="2"/><circle cx="8" cy="13" r="2.5"/><path d="M14 11h4M14 15h4M7 7l9-4"/>',
 "car": '<path d="M3 15l2-6h14l2 6v4H3z"/><circle cx="7.5" cy="16.5" r="1.5"/><circle cx="16.5" cy="16.5" r="1.5"/><path d="M5 9l1.5-4h11L19 9"/>',
 "pin": '<path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "hand": '<path d="M7 11l4-4 3 2 3-2 4 4-7 7z"/><path d="M3 12l4-1M21 12l-4-1"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
 "euro": '<path d="M17 6a7 7 0 1 0 0 12M4 10h9M4 14h9"/>',
 "truck": '<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7z"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
}
def ico(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

NAV = [("index.html","Accueil"),("prestations.html","Nos prestations"),("pros.html","Espace Pros"),("realisations.html","Réalisations"),("contact.html","Contact & Devis")]

CITIES = ["Ajaccio","Porticcio","Bastelicaccia","Alata","Afa","Appietto","Sarrola-Carcopino","Cauro","Grosseto-Prugna","Pietrosella","Propriano","Sartène","Porto-Vecchio"]

BUSINESS = {
 "@context":"https://schema.org","@type":"AutoRepair","@id":SITE_URL+"/#entreprise",
 "name":"Perf&Diag","url":SITE_URL+"/","telephone":PHONE_INTL,"email":EMAIL,
 "description":"Diagnostic électronique automobile, clonage et programmation de calculateurs, codage et clés de voiture à Ajaccio et en Corse-du-Sud.",
 "address":{"@type":"PostalAddress","streetAddress":ADDRESS,"addressLocality":"Ajaccio","postalCode":POSTCODE,"addressRegion":"Corse-du-Sud","addressCountry":"FR"},
 "geo":{"@type":"GeoCoordinates","latitude":41.9192,"longitude":8.7386},
 "areaServed":[{"@type":"City","name":c} for c in CITIES]+[{"@type":"AdministrativeArea","name":"Corse-du-Sud"}],
 "hasMap":MAPS,"priceRange":"€€",
 "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n}} for n in [
   "Diagnostic électronique automobile","Clonage et programmation de calculateurs","Codage et télécodage","Double de clé et antidémarrage","Diagnostic et réparation AdBlue"]],
 "sameAs":[u for u in (FACEBOOK,INSTAGRAM) if u],
}

def head(page, title, desc, extra_ld=None):
    ld = [BUSINESS] + ([extra_ld] if extra_ld else [])
    url = SITE_URL + "/" + ("" if page=="index.html" else page)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="claude:search" content="Site vitrine d'un atelier de diagnostic électronique automobile, programmation de calculateurs et clés de voiture à Ajaccio. Pages prestations, espace garages, réalisations avant/après et formulaire de devis avec plaque d'immatriculation. Design sombre anthracite et rouge, pensé pour le mobile.">
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta name="geo.region" content="FR-2A"><meta name="geo.placename" content="Ajaccio">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Perf&amp;Diag"><meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta name="theme-color" content="#16191c">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%2316191c'/%3E%3Cpath d='M8 22V10h6a4 4 0 0 1 0 8H8' fill='none' stroke='%23e3261c' stroke-width='3'/%3E%3Ccircle cx='23' cy='21' r='3' fill='%23e3261c'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<script type="application/ld+json">{json.dumps(ld if len(ld)>1 else ld[0], ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="index.html" aria-label="Perf&amp;Diag, accueil"><svg width="36" height="36" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="6" fill="#262b30"/><path d="M8 22V10h6a4 4 0 0 1 0 8H8" fill="none" stroke="#e3261c" stroke-width="3"/><circle cx="23" cy="21" r="3" fill="#e3261c"/></svg><span>Perf<b>&amp;</b>Diag<small>Électronique auto · Ajaccio</small></span></a>
<button id="menu" aria-expanded="false" aria-controls="nav" aria-label="Menu">☰</button>
<nav class="main" id="nav">{"".join(f'<a href="{h}"{" aria-current=page" if h==page else ""}>{t}</a>' for h,t in NAV)}</nav>
<a class="btn p call" href="{TEL}">{ico("phone")}{PHONE_DISPLAY}</a>
</div></header>
<main>
'''

def cta_band(title="Un voyant, une panne, une clé ?", text="Envoyez la plaque d'immatriculation ou le modèle de votre véhicule : réponse rapide avec un premier avis et un devis."):
    return f'''<section class="band red"><div class="wrap"><h2>{title}</h2><p class="lead">{text}</p>
<div class="btns"><a class="btn o" href="{TEL}" style="background:#fff;color:#16191c;border-color:#fff">{ico("phone")}Appeler</a><a class="btn o" href="{WA}">{ico("wa")}WhatsApp</a><a class="btn o" href="contact.html">{ico("doc")}Demander un devis</a></div></div></section>'''

def foot():
    soc = "".join(f'<li><a href="{u}">{n}</a></li>' for n,u in (("Facebook",FACEBOOK),("Instagram",INSTAGRAM)) if u)
    return f'''</main>
<footer><div class="wrap"><div class="cols">
<div><a class="logo" href="index.html">Perf<b>&amp;</b>Diag</a><p style="margin-top:12px">Diagnostic électronique, programmation de calculateurs et clés de voiture à Ajaccio. En atelier ou à domicile en Corse-du-Sud.</p></div>
<div><h4>Prestations</h4><ul><li><a href="prestations.html#diagnostic">Diagnostic électronique</a></li><li><a href="prestations.html#calculateurs">Clonage de calculateurs</a></li><li><a href="prestations.html#codage">Codage et autoradio</a></li><li><a href="prestations.html#cles">Clés et antidémarrage</a></li><li><a href="prestations.html#adblue">AdBlue</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="{TEL}">{PHONE_DISPLAY}</a></li><li><a href="{WA}">WhatsApp</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{MAPS}">{ADDRESS}, Corse-du-Sud</a></li>{soc}</ul></div>
<div><h4>Zone d'intervention</h4><p>{", ".join(CITIES)} et toute la Corse-du-Sud.</p></div>
</div>
<div class="legal">© Perf&amp;Diag, Ajaccio · <a href="mentions-legales.html">Mentions légales</a> · Les marques citées appartiennent à leurs propriétaires respectifs.</div>
</div></footer>
<nav class="mbar" aria-label="Contact rapide"><a class="c" href="{TEL}">{ico("phone")}Appeler</a><a class="w" href="{WA}">{ico("wa")}WhatsApp</a><a href="contact.html">{ico("doc")}Devis</a></nav>
<script>{{const b=document.getElementById('menu'),n=document.getElementById('nav');b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}})}}</script>
'''

HERO_ART = '''<svg class="hero-art" viewBox="0 0 560 460" role="img" aria-label="Calculateur électronique relié à une valise de diagnostic">
<defs><linearGradient id="pcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d3b2a"/><stop offset="1" stop-color="#11241a"/></linearGradient>
<linearGradient id="scr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1a2b"/><stop offset="1" stop-color="#091320"/></linearGradient></defs>
<rect x="40" y="70" width="330" height="250" rx="14" fill="#2f353b" stroke="#454c54" stroke-width="2"/>
<rect x="58" y="88" width="294" height="214" rx="6" fill="url(#pcb)"/>
<g stroke="#c9a24a" stroke-width="2" fill="none" opacity=".75">
<path d="M90 120h60v40h40M90 140h40v60h70M90 260h90l20-20h60M260 120v40h50M300 200h40M120 230h-30M230 280v-30"/>
<path d="M200 120l20 20h60M250 280h60v-40"/></g>
<rect x="160" y="150" width="90" height="90" rx="4" fill="#15181b" stroke="#555" />
<text x="205" y="192" fill="#9aa3ad" font-family="Barlow,sans-serif" font-size="13" text-anchor="middle">ECU</text>
<text x="205" y="210" fill="#e3261c" font-family="Barlow,sans-serif" font-size="11" text-anchor="middle">MCU 32 bits</text>
<g fill="#aab"><rect x="150" y="160" width="10" height="4"/><rect x="150" y="175" width="10" height="4"/><rect x="150" y="190" width="10" height="4"/><rect x="150" y="205" width="10" height="4"/><rect x="150" y="220" width="10" height="4"/>
<rect x="250" y="160" width="10" height="4"/><rect x="250" y="175" width="10" height="4"/><rect x="250" y="190" width="10" height="4"/><rect x="250" y="205" width="10" height="4"/><rect x="250" y="220" width="10" height="4"/></g>
<rect x="280" y="110" width="50" height="26" rx="3" fill="#15181b"/><rect x="280" y="250" width="40" height="22" rx="3" fill="#15181b"/>
<rect x="90" y="170" width="38" height="20" rx="3" fill="#15181b"/>
<circle cx="100" cy="110" r="5" fill="#e3261c"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
<rect x="370" y="150" width="34" height="90" rx="4" fill="#1a1d21" stroke="#454c54"/>
<g fill="#c9a24a">'''+"".join(f'<rect x="378" y="{160+i*10}" width="18" height="5" rx="1"/>' for i in range(8))+'''</g>
<path d="M404 195c50 0 40 110 92 110" stroke="#e3261c" stroke-width="6" fill="none" stroke-linecap="round"/>
<rect x="360" y="300" width="180" height="130" rx="14" fill="#2f353b" stroke="#454c54" stroke-width="2"/>
<rect x="374" y="314" width="152" height="86" rx="6" fill="url(#scr)"/>
<polyline points="382,380 400,372 414,376 428,350 442,358 456,340 470,352 486,330 500,338 516,326" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="384" y="334" fill="#eef0f2" font-family="Barlow,sans-serif" font-size="12">P20E8 · AdBlue</text>
<text x="384" y="350" fill="#1fa855" font-family="Barlow,sans-serif" font-size="11">Communication OK</text>
<circle cx="386" cy="415" r="5" fill="#1fa855"/><circle cx="402" cy="415" r="5" fill="#e3261c"/>
<path d="M120 320v60h150" stroke="#454c54" stroke-width="5" fill="none"/>
<g transform="translate(270 356)"><rect width="70" height="48" rx="8" fill="#e3261c"/><path d="M20 30v-8a15 15 0 0 1 30 0v8" stroke="#fff" stroke-width="4" fill="none"/><rect x="14" y="26" width="42" height="16" rx="3" fill="#fff"/></g>
<text x="40" y="52" fill="#a3abb4" font-family="Barlow,sans-serif" font-size="14">Lecture · Clonage · Programmation</text>
</svg>'''

FAQ = [
 ("Mon voyant moteur est allumé : pouvez-vous trouver la panne ?","Oui. On commence par lire les codes défauts avec un outil adapté à la marque, puis on contrôle les capteurs, le faisceau et les valeurs en direct pour trouver la vraie cause, au lieu de remplacer des pièces au hasard."),
 ("J'ai un message « Défaut AdBlue, démarrage impossible dans X km ». Que faire ?","Ne laissez pas le compteur arriver à zéro. Le défaut vient souvent d'un capteur NOx, de la pompe, de l'injecteur, du réservoir chauffant ou d'une qualité d'AdBlue. Perf&Diag diagnostique le circuit AdBlue (SCR), répare ou remplace l'élément en cause et réinitialise le système."),
 ("Peut-on monter un calculateur d'occasion sur ma voiture ?","Dans la plupart des cas, oui : on clone les données de votre ancien calculateur (BSI, BCM, calculateur moteur, EZS Mercedes…) dans la pièce d'occasion, pour qu'elle reconnaisse vos clés et votre véhicule sans passer par la concession."),
 ("J'ai perdu toutes mes clés, est-ce possible de refaire une clé ?","Oui, pour un grand nombre de modèles : fabrication d'une nouvelle clé et programmation sur l'antidémarrage, même sans clé d'origine. Indiquez la plaque ou le modèle pour une réponse précise."),
 ("Mon autoradio d'origine affiche « CODE » ou bipe après un changement de batterie.","On récupère le code ou on appaire l'autoradio au véhicule pour supprimer le bip antivol, sur la plupart des marques."),
 ("Vous déplacez-vous ?","Oui, à Ajaccio et dans toute la Corse-du-Sud (Porticcio, Propriano, Sartène, Porto-Vecchio…), chez vous ou directement au garage. Les interventions lourdes se font à l'atelier."),
 ("Travaillez-vous pour les garages ?","Oui, c'est une grosse partie de l'activité : garages, carrossiers et vendeurs de véhicules d'occasion me sous-traitent le diagnostic avancé, les codages et la programmation. Voir l'Espace Pros."),
]

def faq_html(items):
    return "".join(f'<details class="q"><summary>{q}</summary><div>{a}</div></details>' for q,a in items)
def faq_ld(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}

SERV = [
 ("diagnostic","diag","Diagnostic électronique","Lecture et effacement des défauts, recherche de pannes électriques et électroniques sur toutes marques, y compris les véhicules récents sécurisés."),
 ("calculateurs","chip","Clonage de calculateurs","Transfert des données de votre ancien calculateur (BSI, BCM, moteur, EZS) vers une pièce d'occasion : vous évitez le prix du neuf en concession."),
 ("codage","code","Codage et télécodage","Autoradio d'origine (suppression du bip antivol), activation d'options, adaptation de pièces après remplacement."),
 ("cles","key","Clés et antidémarrage","Double de clé, perte totale de clés, programmation de télécommandes et dépannage d'antidémarrage."),
]

def page_index():
    h = head("index.html","Diagnostic auto, calculateurs et clés à Ajaccio | Perf&Diag",
      "Perf&Diag à Ajaccio : diagnostic électronique automobile, solution AdBlue, clonage et programmation de calculateurs, codage autoradio et double de clé. Atelier et déplacement en Corse-du-Sud.", faq_ld(FAQ))
    cards = "".join(f'<a class="card" href="prestations.html#{a}"><div class="ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p><span class="more">En savoir plus →</span></a>' for a,i,t,d in SERV)
    symp = [("warn","Voyant moteur allumé","Perte de puissance, mode dégradé"),("drop","Défaut AdBlue","« Démarrage impossible dans X km »"),("bolt","Ne démarre plus","Antidémarrage, BSI, défaut de communication"),("key","Clé perdue ou HS","Double, perte totale, télécommande"),("radio","Autoradio bloqué","Demande de code, bip antivol"),("chip","Pièce d'occasion à monter","Calculateur, boîtier, tableau de bord")]
    sy = "".join(f'<div>{ico(i)}<p style="margin:0"><b>{t}</b><span>{d}</span></p></div>' for i,t,d in symp)
    return h + f'''
<section class="hero"><div class="wrap">
<div>
<h1>Diagnostic électronique automobile <span>à Ajaccio</span></h1>
<p class="lead">J'interviens là où la mécanique classique s'arrête : pannes électroniques complexes, programmation et clonage de calculateurs, codage, clés et antidémarrage. Pour les particuliers comme pour les garages.</p>
<div class="btns"><a class="btn p" href="{TEL}">{ico("phone")}Appeler maintenant</a><a class="btn wa" href="{WA}">{ico("wa")}WhatsApp</a><a class="btn o" href="contact.html">{ico("doc")}Devis gratuit</a></div>
<ul class="zone"><li><b>Atelier</b> à Ajaccio</li><li><b>Déplacement</b> en Corse-du-Sud</li><li><b>Toutes marques</b></li></ul>
</div>
{HERO_ART}
</div></section>

<section class="band"><div class="wrap">
<h2>Ce que fait Perf&amp;Diag</h2>
<p class="lead">Quatre métiers techniques, expliqués simplement. Le but : trouver la vraie panne et vous éviter une facture de concession quand une autre solution existe.</p>
<div class="grid" style="margin-top:32px">{cards}</div>
</div></section>

<section class="band alt"><div class="wrap">
<h2>Votre voiture vous fait ça ?</h2>
<p class="lead">Les problèmes les plus fréquents à Ajaccio et en Corse-du-Sud. Ils se règlent souvent sans changer de pièce neuve.</p>
<div class="symp" style="margin-top:28px">{sy}</div>
</div></section>

<section class="band"><div class="wrap split">
<div class="aud"><span class="tag">Particuliers</span><h3>En panne, voyant allumé, clé perdue ?</h3>
<ul class="ticks"><li>Diagnostic précis avant toute réparation</li><li>Solution moins chère que la concession quand c'est possible</li><li>Intervention à l'atelier ou chez vous</li><li>Devis clair avant de commencer</li></ul>
<a class="btn p" href="contact.html">Demander un devis</a></div>
<div class="aud pro"><span class="tag">Garages et professionnels</span><h3>Sous-traitez l'électronique</h3>
<ul class="ticks"><li>Diagnostic avancé, codage, programmation</li><li>Déplacement dans votre atelier</li><li>Clonage de calculateurs et clés pour vos clients</li><li>Préparation électronique des véhicules d'occasion</li></ul>
<a class="btn o" href="pros.html">Voir l'Espace Pros</a></div>
</div></section>

<section class="band alt"><div class="wrap">
<h2>Comment ça se passe</h2>
<div class="steps" style="margin-top:28px">
<div class="step"><h3>Vous me contactez</h3><p>Par téléphone, WhatsApp ou formulaire, avec la plaque ou le modèle du véhicule et le problème.</p></div>
<div class="step"><h3>Premier avis</h3><p>Je vous dis ce qui est faisable, comment, et à quel prix.</p></div>
<div class="step"><h3>Diagnostic et intervention</h3><p>À l'atelier d'Ajaccio ou sur place en Corse-du-Sud, avec le matériel adapté à la marque.</p></div>
<div class="step"><h3>Véhicule rendu fonctionnel</h3><p>Contrôle final, effacement des défauts et explications sur ce qui a été fait.</p></div>
</div></div></section>

<section class="band"><div class="wrap">
<h2>Zone d'intervention : Ajaccio et Corse-du-Sud</h2>
<p class="lead">Atelier à Ajaccio, déplacements dans tout le 2A pour les particuliers et les garages.</p>
<ul class="zone">{"".join(f"<li>{c}</li>" for c in CITIES)}</ul>
<p style="margin-top:24px"><a class="btn o" href="{MAPS}">{ico("pin")}Voir sur Google Maps</a></p>
</div></section>

<section class="band alt"><div class="wrap" style="max-width:900px">
<h2>Questions fréquentes</h2>
{faq_html(FAQ)}
</div></section>
{cta_band()}
''' + foot()

def page_prestations():
    h = head("prestations.html","Prestations : diagnostic, calculateurs, codage, clés, AdBlue | Perf&Diag Ajaccio",
      "Diagnostic électronique toutes marques, clonage BSI/BCM/ECU/EZS, codage autoradio, double de clé et antidémarrage, réparation AdBlue à Ajaccio et en Corse-du-Sud.")
    brands = ["Peugeot","Citroën","DS","Renault","Dacia","Fiat","Jeep","Alfa Romeo","Mercedes","BMW","Volkswagen","Audi","Seat","Skoda","Ford","Opel","Toyota","Nissan","Kia","Hyundai"]
    svc = [
     ("diagnostic","01","Diagnostic électronique complet",
      "Un voyant allumé n'indique pas toujours la pièce à changer. Je lis les défauts mémorisés, j'analyse les valeurs en direct et je contrôle le circuit électrique pour trouver la cause réelle.",
      ["Lecture et effacement des codes défauts, tous calculateurs","Recherche de pannes électriques : faisceaux, masses, capteurs, alimentations","Véhicules récents sécurisés : Fiat, Jeep, Mercedes, Peugeot, Citroën (passerelle de sécurité)","Pertes de communication, mode dégradé, consommation batterie anormale","Calibrations et apprentissages après remplacement de pièces"],
      "Pour qui","Vous avez un voyant allumé, une panne qui revient, ou un garage n'a pas trouvé l'origine du problème."),
     ("calculateurs","02","Clonage et programmation de calculateurs",
      "Un calculateur neuf en concession coûte cher et doit souvent être codé chez le constructeur. Avec une pièce d'occasion et un clonage, votre véhicule redémarre comme avant, pour une fraction du prix.",
      ["Clonage BSI et BCM (boîtiers de servitude)","Calculateurs moteur (ECU) et boîtes de vitesses","Boîtiers EZS / ELV Mercedes (contacteur, verrou de direction)","Tableaux de bord et modules d'antidémarrage","Sauvegarde des données avant toute intervention"],
      "Le principe","On lit les données de votre ancien calculateur (immobilisation, codage, kilométrage, numéro de châssis) et on les écrit dans la pièce d'occasion. Elle devient compatible avec vos clés et votre voiture."),
     ("codage","03","Codage et télécodage d'équipements",
      "Après un changement de pièce ou de batterie, beaucoup d'équipements doivent être codés pour fonctionner. Je m'en occupe sans passage en concession.",
      ["Autoradio d'origine : code, appairage, suppression du bip antivol","Activation d'options présentes sur le véhicule","Codage d'injecteurs, adaptation de boîtiers et de capteurs","Mise à jour et réinitialisation de calculateurs","Remise à zéro des entretiens et des voyants de service"],
      "Bon à savoir","Indiquez le modèle exact et ce que vous voulez activer : je vous dis tout de suite si c'est possible sur votre véhicule."),
     ("cles","04","Clés et antidémarrage",
      "Clé perdue, cassée ou volée, télécommande qui ne répond plus, voiture qui refuse de démarrer à cause de l'antidémarrage : intervention à l'atelier ou sur place.",
      ["Double de clé et clé de secours","Perte totale de clés : nouvelle clé programmée sans clé d'origine","Remplacement de coque et de télécommande","Programmation de transpondeurs","Dépannage de systèmes antidémarrage"],
      "Pratique","Pour une perte totale, je peux me déplacer jusqu'au véhicule en Corse-du-Sud. Pensez à avoir la carte grise et une pièce d'identité."),
     ("adblue","+","Solution AdBlue et antipollution",
      "Message « Défaut AdBlue » ou « Démarrage impossible dans X km » ? Le compte à rebours est réel : faites diagnostiquer avant qu'il arrive à zéro.",
      ["Diagnostic complet du système SCR (AdBlue)","Contrôle des capteurs NOx, de la pompe, de l'injecteur et du chauffage","Remise en état et réinitialisation après réparation","Diagnostic FAP, vanne EGR et sondes lambda","Remise en conformité pour le contrôle technique"],
      "Important","Les interventions se font dans le respect de la réglementation : le système antipollution est réparé, pas supprimé. C'est aussi ce qui permet de passer le contrôle technique sans souci."),
    ]
    body = "".join(f'''<article class="svc" id="{a}"><div><span class="num">{n}</span><h2>{t}</h2><p class="lead">{intro}</p></div>
<div><ul class="ticks">{"".join(f"<li>{x}</li>" for x in li)}</ul><aside><h3>{at}</h3><p style="margin:0;color:var(--mute)">{ad}</p></aside></div></article>''' for a,n,t,intro,li,at,ad in svc)
    return h + f'''
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="index.html">Accueil</a> › Nos prestations</div>
<h1>Nos prestations en électronique automobile à Ajaccio</h1>
<p class="lead">Diagnostic, calculateurs, codage, clés et AdBlue : tout ce qui touche à l'électronique de votre véhicule, toutes marques, en atelier ou en déplacement en Corse-du-Sud.</p>
<div class="btns" style="margin-top:12px">{"".join(f'<a class="btn o" href="#{a}">{t}</a>' for a,_,t,_ in SERV)}<a class="btn o" href="#adblue">AdBlue</a></div>
</div></section>
<section><div class="wrap">{body}</div></section>
<section class="band alt"><div class="wrap"><h2>Marques prises en charge</h2><p class="lead">Liste non exhaustive : demandez pour votre modèle.</p><ul class="brands">{"".join(f"<li>{b}</li>" for b in brands)}</ul></div></section>
{cta_band("Votre véhicule est-il compatible ?","Envoyez la plaque ou le modèle exact : je vous réponds avec la faisabilité et un devis.")}
''' + foot()

def page_pros():
    h = head("pros.html","Espace Pros : sous-traitance électronique pour garages | Perf&Diag Ajaccio",
      "Garages, carrossiers, négociants VO en Corse-du-Sud : sous-traitez le diagnostic avancé, le codage, la programmation de calculateurs et les clés à Perf&Diag, Ajaccio.")
    adv = [("truck","Je viens à votre atelier","Déplacement à Ajaccio et en Corse-du-Sud : le véhicule reste chez vous."),("gear","Le matériel que vous n'avez pas","Outils constructeurs et programmateurs pour les véhicules sécurisés et les calculateurs."),("euro","Vous gardez votre client","Vous facturez votre client, je vous facture la prestation. Aucun contact direct sans votre accord."),("clock","Réactivité","Réponse rapide pour ne pas immobiliser vos ponts plus longtemps que nécessaire.")]
    who = [("Garages mécaniques","Pannes électroniques introuvables, codage d'injecteurs, apprentissages, calculateurs à remplacer."),("Carrossiers","Calibrations et codages après remplacement de pièces, effacement des défauts airbags et capteurs après choc."),("Négociants et vendeurs VO","Préparation électronique des véhicules avant la vente : défauts, clés manquantes, autoradio, voyants."),("Dépanneurs et loueurs","Doubles de clés, perte totale, véhicules immobilisés par l'antidémarrage.")]
    return h + f'''
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="index.html">Accueil</a> › Espace Pros</div>
<h1>Espace Pros : votre partenaire électronique en Corse-du-Sud</h1>
<p class="lead">Garages, carrossiers et vendeurs de véhicules d'occasion : confiez-moi la partie électronique et programmation que vous ne faites pas en interne. Vous gardez la relation client, je m'occupe de la technique.</p>
<div class="btns"><a class="btn p" href="contact.html?pro=1">Proposer un partenariat</a><a class="btn wa" href="{WA}">{ico("wa")}WhatsApp pro</a></div>
</div></section>
<section class="band"><div class="wrap"><h2>Pourquoi sous-traiter à Perf&amp;Diag</h2>
<div class="grid" style="margin-top:28px">{"".join(f'<div class="card"><div class="ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i,t,d in adv)}</div></div></section>
<section class="band alt"><div class="wrap"><h2>Pour qui ?</h2>
<div class="g2" style="margin-top:28px">{"".join(f'<div class="aud"><h3>{t}</h3><p style="color:var(--mute);margin:0">{d}</p></div>' for t,d in who)}</div></div></section>
<section class="band"><div class="wrap"><h2>Ce que je prends en charge</h2>
<div class="split" style="margin-top:20px"><ul class="ticks"><li>Diagnostic avancé toutes marques</li><li>Accès aux véhicules sécurisés (passerelles FCA, Mercedes, PSA)</li><li>Clonage BSI, BCM, ECU, EZS, tableaux de bord</li><li>Programmation et codage après remplacement</li></ul>
<ul class="ticks"><li>Clés : doubles, perte totale, télécommandes</li><li>Autoradios : codes et appairage</li><li>Diagnostic AdBlue, FAP, EGR</li><li>Calibrations et apprentissages</li></ul></div></div></section>
<section class="band alt"><div class="wrap"><h2>Comment fonctionne le partenariat</h2>
<div class="steps" style="margin-top:28px"><div class="step"><h3>Premier contact</h3><p>On fait connaissance et on voit vos besoins habituels.</p></div><div class="step"><h3>Vous m'envoyez le dossier</h3><p>Plaque, symptômes et codes défauts par WhatsApp.</p></div><div class="step"><h3>Intervention</h3><p>Chez vous ou à l'atelier, au créneau convenu.</p></div><div class="step"><h3>Facturation pro</h3><p>Facture à votre nom, tarifs partenaires.</p></div></div></div></section>
{cta_band("Travaillons ensemble","Un appel suffit pour mettre en place un partenariat avec votre garage.")}
''' + foot()

def page_realisations():
    h = head("realisations.html","Réalisations avant / après : calculateurs, clés, diagnostic | Perf&Diag Ajaccio",
      "Exemples d'interventions de Perf&Diag à Ajaccio : clonage de calculateurs, programmation de clés, diagnostic électronique et réparation AdBlue, en photos avant / après.")
    jobs = [("calc","Calculateurs","Clonage BSI","Remplacement d'une BSI par une pièce d'occasion clonée"),
            ("cles","Clés","Perte totale de clés","Nouvelle clé programmée sur l'antidémarrage"),
            ("diag","Diagnostic","Voyant moteur","Recherche de panne et contrôle du faisceau"),
            ("adblue","AdBlue","Défaut SCR","Diagnostic et réparation du circuit AdBlue"),
            ("calc","Calculateurs","EZS Mercedes","Clonage du contacteur électronique"),
            ("codage","Codage","Autoradio d'origine","Appairage et suppression du bip antivol")]
    cards = "".join(f'<article class="job" data-c="{c}"><div class="ba"><div class="ph"><em>Avant</em>Photo à venir</div><div class="ph after"><em>Après</em>Photo à venir</div></div><div class="t"><span class="k">{k}</span><h3>{t}</h3><p>{d}</p></div></article>' for c,k,t,d in jobs)
    f = [("all","Tout"),("diag","Diagnostic"),("calc","Calculateurs"),("codage","Codage"),("cles","Clés"),("adblue","AdBlue")]
    return h + f'''
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="index.html">Accueil</a> › Réalisations</div>
<h1>Réalisations : interventions avant / après</h1>
<p class="lead">Quelques exemples d'interventions sur calculateurs, clés et véhicules, à Ajaccio et en Corse-du-Sud.</p></div></section>
<section class="band"><div class="wrap">
<div class="filters" role="group" aria-label="Filtrer">{"".join(f'<button type="button" data-f="{a}" aria-pressed="{str(a=="all").lower()}">{t}</button>' for a,t in f)}</div>
<div class="gal" id="gal">{cards}</div>
<p style="margin-top:20px;color:var(--mute);font-size:14px">Emplacements prêts à recevoir les photos de vos interventions.</p>
</div></section>
{cta_band()}
''' + foot() + '''<script>{const bs=document.querySelectorAll('.filters button'),js=document.querySelectorAll('.job');bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));js.forEach(j=>j.hidden=!(b.dataset.f==='all'||j.dataset.c===b.dataset.f))}))}</script>
'''

def page_contact():
    h = head("contact.html","Contact et devis : diagnostic auto à Ajaccio | Perf&Diag",
      "Demandez un devis à Perf&Diag, Ajaccio : indiquez la plaque ou le modèle de votre véhicule. Appel, WhatsApp, e-mail. Atelier et déplacement en Corse-du-Sud.")
    opts = ["Diagnostic / voyant allumé","Problème AdBlue","Calculateur (clonage, programmation)","Codage / autoradio","Clé / antidémarrage","Partenariat garage / pro","Autre"]
    return h + f'''
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="index.html">Accueil</a> › Contact &amp; Devis</div>
<h1>Contact et demande de devis</h1>
<p class="lead">Le plus rapide : un appel ou un message WhatsApp avec la plaque d'immatriculation. Sinon, remplissez le formulaire ci-dessous.</p></div></section>
<section class="band"><div class="wrap g2" style="align-items:start">
<div>
<form class="devis" id="f" novalidate>
<div class="full seg" role="radiogroup" aria-label="Vous êtes"><label><input type="radio" name="type" value="Particulier" checked> Particulier</label><label><input type="radio" name="type" value="Professionnel" id="tpro"> Garage / pro</label></div>
<div><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" required></div>
<div><label for="plaque">Plaque d'immatriculation</label><input id="plaque" name="plaque" class="plate" placeholder="AA-123-AA" maxlength="12" autocomplete="off"></div>
<div><label for="modele">ou modèle <small>(marque, modèle, année)</small></label><input id="modele" name="modele" placeholder="Peugeot 308 2018"></div>
<div class="full"><label for="besoin">Besoin</label><select id="besoin" name="besoin">{"".join(f"<option>{o}</option>" for o in opts)}</select></div>
<div class="full"><label for="msg">Décrivez le problème</label><textarea id="msg" name="msg" placeholder="Voyant allumé depuis…, message affiché…, clé perdue…"></textarea></div>
<div class="full"><label for="lieu">Commune <small>(pour un déplacement)</small></label><input id="lieu" name="lieu" placeholder="Ajaccio"></div>
<p class="full" id="err" role="alert" style="color:var(--red2);margin:0"></p>
<div class="full btns"><button class="btn p" type="submit">{ico("doc")}Préparer ma demande</button></div>
</form>
<div id="sent" aria-live="polite"><h3>Votre demande est prête</h3><p style="color:var(--mute)">Choisissez comment l'envoyer :</p><div class="btns"><a class="btn wa" id="sw" href="#">{ico("wa")}Envoyer par WhatsApp</a><a class="btn o" id="sm" href="#">{ico("mail")}Envoyer par e-mail</a></div></div>
</div>
<div class="info">
<a class="row" href="{TEL}">{ico("phone")}<p style="margin:0"><b>{PHONE_DISPLAY}</b><span>Appel direct</span></p></a>
<a class="row" href="{WA}">{ico("wa")}<p style="margin:0"><b>WhatsApp</b><span>Envoyez photos du tableau de bord et plaque</span></p></a>
<a class="row" href="mailto:{EMAIL}">{ico("mail")}<p style="margin:0"><b>{EMAIL}</b><span>E-mail</span></p></a>
<a class="row" href="{MAPS}">{ico("pin")}<p style="margin:0"><b>{ADDRESS}, Corse-du-Sud</b><span>Itinéraire et avis Google</span></p></a>
<div class="row">{ico("clock")}<p style="margin:0"><b>{HOURS}</b><span>Déplacements dans tout le 2A</span></p></div>
</div>
</div></section>
''' + foot() + f'''<script>{{
const f=document.getElementById('f'),s=document.getElementById('sent'),e=document.getElementById('err');
if(/pro=1/.test(location.search)){{document.getElementById('tpro').checked=true;document.getElementById('besoin').value='Partenariat garage / pro'}}
f.addEventListener('submit',ev=>{{ev.preventDefault();const d=new FormData(f);
if(!d.get('nom').trim()||!d.get('tel').trim()){{e.textContent='Merci d\\'indiquer votre nom et votre téléphone.';return}}
if(!d.get('plaque').trim()&&!d.get('modele').trim()){{e.textContent='Indiquez la plaque ou le modèle du véhicule.';return}}
e.textContent='';
const t=['Demande de devis Perf&Diag','Type : '+d.get('type'),'Nom : '+d.get('nom'),'Tél : '+d.get('tel'),'Plaque : '+(d.get('plaque')||'-'),'Modèle : '+(d.get('modele')||'-'),'Besoin : '+d.get('besoin'),'Commune : '+(d.get('lieu')||'-'),'Message : '+(d.get('msg')||'-')].join('\\n');
document.getElementById('sw').href='https://wa.me/{WHATSAPP}?text='+encodeURIComponent(t);
document.getElementById('sm').href='mailto:{EMAIL}?subject='+encodeURIComponent('Demande de devis - '+d.get('besoin'))+'&body='+encodeURIComponent(t);
s.classList.add('on');s.scrollIntoView({{block:'center'}})}});
document.getElementById('plaque').addEventListener('input',ev=>{{ev.target.value=ev.target.value.toUpperCase()}});
}}</script>
'''

def page_mentions():
    h = head("mentions-legales.html","Mentions légales | Perf&Diag Ajaccio","Mentions légales du site Perf&Diag, diagnostic électronique automobile à Ajaccio.")
    return h + f'''
<section class="page-hero"><div class="wrap"><h1>Mentions légales</h1></div></section>
<section class="band"><div class="wrap" style="max-width:820px">
<h3>Éditeur du site</h3><p>Perf&amp;Diag, entreprise individuelle (forme à préciser)<br>Adresse : {ADDRESS}, {POSTCODE} Ajaccio<br>SIRET : à compléter<br>Téléphone : {PHONE_DISPLAY} · E-mail : {EMAIL}<br>Directeur de la publication : à compléter</p>
<h3>Hébergement</h3><p>Hébergeur : à compléter (nom, adresse, téléphone).</p>
<h3>Données personnelles</h3><p>Les informations envoyées via le formulaire (nom, téléphone, véhicule) servent uniquement à répondre à votre demande de devis. Elles ne sont ni cédées ni revendues. Vous pouvez demander leur suppression à {EMAIL}.</p>
<h3>Propriété intellectuelle</h3><p>Les textes et photos de ce site appartiennent à Perf&amp;Diag. Les marques automobiles citées appartiennent à leurs propriétaires et sont mentionnées à titre indicatif de compatibilité.</p>
</div></section>
''' + foot()

PAGES = {"index.html":page_index,"prestations.html":page_prestations,"pros.html":page_pros,"realisations.html":page_realisations,"contact.html":page_contact,"mentions-legales.html":page_mentions}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(fn() + "</body>\n</html>\n")
    with open(os.path.join(OUT,"robots.txt"),"w") as fh:
        fh.write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    with open(os.path.join(OUT,"sitemap.xml"),"w") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{SITE_URL}/{'' if n=='index.html' else n}</loc></url>\n" for n in PAGES) + "</urlset>\n")
    print("OK", list(PAGES))
