#!/usr/bin/env python3
"""Génère le site statique Perf&Diag dans ../site/.
Modifier les infos ci-dessous puis relancer :  python3 site-src/build.py
"""
import json, os, urllib.parse, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")

# ---------- INFOS DE L'ENTREPRISE ----------
SITE_URL = "https://perfndiag.com"   # domaine (à confirmer)
PHONE_DISPLAY = "07 76 71 25 95"
PHONE_INTL = "+33776712595"
WHATSAPP = "33776712595"
EMAIL = "perfndiag@gmail.com"
STREET = ""                                      # pas de local : activité mobile
POSTCODE = "20000"
HOURS_TXT = "Tous les jours : 9h00 - 19h30"
HOURS_LD = ["Mo-Su 09:00-19:30"]
MAPS = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote("Perf&Diag Ajaccio")
FACEBOOK = ""
INSTAGRAM = "https://www.instagram.com/perfndiag/"
TIKTOK = "https://www.tiktok.com/@perndiag"
GOOGLE_AVIS = "https://g.page/r/CXcQPnTMpBZLEBM/review"   # lien « Demander des avis » de la fiche Google
# -------------------------------------------

WA = f"https://wa.me/{WHATSAPP}?text=" + urllib.parse.quote("Bonjour Perf&Diag, j'ai besoin d'un renseignement pour mon véhicule : ")
TEL = f"tel:{PHONE_INTL}"
ADDR_TXT = (STREET + ", " if STREET else "") + f"{POSTCODE} Ajaccio, Corse"

I = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "wa": '<path d="M3 21l1.7-5A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 9c0 3 3 6 6 6l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2z"/>',
 "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h7"/>',
 "gauge": '<path d="M4 18a9 9 0 1 1 16 0"/><path d="M12 14l4-5"/><circle cx="12" cy="14" r="1.5"/>',
 "leaf": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19l7-7"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="1"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "pin": '<path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "car": '<path d="M3 16l2-6.5A2 2 0 0 1 7 8h10a2 2 0 0 1 2 1.5L21 16v3h-3v-2H6v2H3z"/><circle cx="7.5" cy="13.5" r="1"/><circle cx="16.5" cy="13.5" r="1"/>',
 "diag": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M9 8l-2 2 2 2M15 8l2 2-2 2"/>',
 "clone": '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',
 "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13 6l-2 12"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M14 9l2 2"/>',
 "warn": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/>',
 "drop": '<path d="M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11z"/>',
 "cloud": '<path d="M7 15a4 4 0 0 1 .5-8A5 5 0 0 1 17 8a3.5 3.5 0 0 1 0 7z"/><path d="M5 19h14M8 22h8"/>',
 "cycle": '<path d="M4 12a8 8 0 0 1 14-5l2 2M20 12a8 8 0 0 1-14 5l-2-2"/><path d="M20 4v5h-5M4 20v-5h5"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "radio": '<rect x="3" y="7" width="18" height="12" rx="2"/><circle cx="8" cy="13" r="2.5"/><path d="M14 11h4M14 15h4M7 7l9-4"/>',
 "sliders": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
 "save": '<path d="M5 3h11l3 3v15H5z"/><path d="M8 3v5h7V3M8 14h8v7H8z"/>',
 "fuel": '<path d="M4 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16M3 21h12M4 10h10"/><path d="M14 8h2a2 2 0 0 1 2 2v6a1.5 1.5 0 0 0 3 0V8l-3-3"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "truck": '<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7z"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "euro": '<path d="M17 6a7 7 0 1 0 0 12M4 10h9M4 14h9"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "tool": '<path d="M14 6a4 4 0 0 0 5 5l-9 9a2 2 0 0 1-3-3l9-9a4 4 0 0 0-2-2z"/>',
 "star": '<path d="M12 3l2.8 5.8 6.2.9-4.5 4.4 1.1 6.3L12 17.4l-5.6 3 1.1-6.3L3 9.7l6.2-.9z"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}
def ico(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

P_HOME, P_PERF, P_ANTI, P_ELEC, P_PRO, P_REAL, P_CONT, P_ML, P_CLES = ("index.html","reprogrammation-moteur-ajaccio.html","solution-adblue-fap-egr-ajaccio.html","diagnostic-electronique-ajaccio.html","espace-pros.html","realisations.html","contact.html","mentions-legales.html","cle-voiture-ajaccio.html")
NAV = [(P_PERF,"gauge","Performance"),(P_ANTI,"leaf","Antipollution"),(P_ELEC,"chip","Électronique"),(P_PRO,"truck","Espace Pros"),(P_REAL,"tool","Réalisations"),(P_CONT,"cal","Rendez-vous")]
CITIES = ["Ajaccio","Porticcio","Bastelicaccia","Alata","Afa","Appietto","Sarrola-Carcopino","Cauro","Grosseto-Prugna","Pietrosella","Propriano","Sartène","Porto-Vecchio","Bonifacio"]

BUSINESS = {
 "@context":"https://schema.org","@type":"AutoRepair","@id":SITE_URL+"/#entreprise",
 "name":"Perf&Diag","url":SITE_URL+"/","telephone":PHONE_INTL,"email":EMAIL,
 "image":SITE_URL+"/og.png","logo":SITE_URL+"/img/logo-perfdiag.webp",
 "description":"Reprogrammation moteur, solutions AdBlue, FAP et EGR, diagnostic électronique, clonage de calculateurs, codage et clés de voiture à Ajaccio et en Corse-du-Sud.",
 "address":{"@type":"PostalAddress","addressLocality":"Ajaccio","addressRegion":"Corse-du-Sud","addressCountry":"FR"},
 "openingHours":HOURS_LD,
 "areaServed":[{"@type":"City","name":c} for c in CITIES]+[{"@type":"AdministrativeArea","name":"Corse-du-Sud"}],
 "priceRange":"€€",
 "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n,"areaServed":"Corse-du-Sud"}} for n in [
   "Reprogrammation moteur","Solution AdBlue","Solution FAP","Solution EGR","Diagnostic électronique automobile",
   "Clonage et programmation de calculateurs","Réparation de calculateur airbag après choc","Codage et télécodage","Double de clé et antidémarrage"]],
 "sameAs":[u for u in (FACEBOOK,INSTAGRAM,TIKTOK) if u],
}

def crumbs_ld(page, name):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Accueil","item":SITE_URL+"/"},
      {"@type":"ListItem","position":2,"name":name,"item":f"{SITE_URL}/{page}"}]}

def head(page, title, desc, lds=()):
    url = SITE_URL + "/" + ("" if page==P_HOME else page)
    ld = [BUSINESS, *lds]
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h==page else ""}>{ico(i)}{t}</a>' for h,i,t in NAV)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="claude:search" content="Site vitrine d'un spécialiste automobile mobile à Ajaccio : reprogrammation moteur, solutions AdBlue, FAP et EGR, diagnostic électronique, calculateurs et clés. Grand titre futuriste sur fond noir avec un sélecteur de véhicule marque, modèle, année, énergie, puis formulaire de devis. Style noir et rouge, typographie large type sport automobile.">
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="geo.region" content="FR-2A"><meta name="geo.placename" content="Ajaccio"><meta name="geo.position" content="41.9192;8.7386"><meta name="ICBM" content="41.9192, 8.7386">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Perf&amp;Diag">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE_URL}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a0a0c">
<link rel="icon" href="favicon.png" type="image/png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,400;0,600;0,700;1,800;1,900&family=Orbitron:wght@700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=20261222">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body data-wa="{WHATSAPP}" data-mail="{EMAIL}">
<a class="sr" href="#contenu">Aller au contenu</a>
<header class="top"><div class="wrap">
<a class="logo" href="index.html" aria-label="Perf&amp;Diag, électronique automobile, accueil"><img src="img/logo-icon.webp" width="69" height="30" alt=""><img class="lkimg" src="img/logo-texte.webp" width="160" height="40" alt="Perf&amp;Diag, électronique automobile"></a>
<nav class="main" id="nav" aria-label="Navigation principale">{nav}</nav>
<a class="chip" href="{P_CONT}#devis">{ico("pin")}Mobile : Ajaccio · 2A</a>
<button id="menu" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu">{ico("menu")}</button>
</div></header>
<main id="contenu">
'''

def cta(title="Devis gratuit", text="Envoyez la plaque d'immatriculation ou le modèle de votre véhicule : premier avis et devis rapides, à Ajaccio ou en déplacement en Corse-du-Sud.", wa=WA):
    return f'''<section class="cta"><div class="wrap"><div><h2>{title}</h2><p>{text}</p></div>
<div class="btns"><a class="btn w" href="{TEL}">{ico("phone")}{PHONE_DISPLAY}</a><a class="btn o" href="{wa}" target="_blank" rel="noopener">{ico("wa")}WhatsApp</a></div></div></section>'''

def foot():
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n,u in (("Facebook",FACEBOOK),("Instagram @perfndiag",INSTAGRAM),("TikTok @perndiag",TIKTOK)) if u)
    return f'''</main>
<footer><div class="wrap"><div class="cols">
<div><a class="logo" href="index.html" aria-label="Perf&amp;Diag, accueil"><img src="img/logo-icon.webp" width="69" height="30" alt=""><img class="lkimg" src="img/logo-texte.webp" width="160" height="40" alt="Perf&amp;Diag, électronique automobile"></a><p style="margin-top:16px">Votre centre technique automobile à Ajaccio : reprogrammation, antipollution, diagnostic électronique, calculateurs et clés. Intervention mobile à Ajaccio et dans toute la Corse-du-Sud.</p></div>
<div><h4>Prestations</h4><ul><li><a href="{P_PERF}">Reprogrammation moteur</a></li><li><a href="{P_ANTI}#adblue">Solution AdBlue</a></li><li><a href="{P_ANTI}#fap">Solution FAP</a></li><li><a href="{P_ANTI}#egr">Solution EGR</a></li><li><a href="{P_ELEC}">Diagnostic électronique</a></li><li><a href="{P_ELEC}#calculateurs">Clonage de calculateurs</a></li><li><a href="{P_CLES}">Clés et antidémarrage</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="{TEL}">{PHONE_DISPLAY}</a></li><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Intervention mobile : Ajaccio et Corse-du-Sud</li><li>{HOURS_TXT}, sur rendez-vous</li>{soc}</ul><a class="gavis" href="{GOOGLE_AVIS}" target="_blank" rel="noopener">{ico("star")}Laisser un avis Google</a></div>
<div><h4>Zone d'intervention</h4><p>{", ".join(CITIES)} et toute la Corse-du-Sud.</p><p><a href="{P_PRO}">Espace garages et pros →</a></p></div>
</div>
<div class="legal">© Perf&amp;Diag, Ajaccio · <a href="{P_ML}">Mentions légales et confidentialité</a> · Les marques citées appartiennent à leurs propriétaires et sont mentionnées à titre de compatibilité.</div>
</div></footer>
<nav class="mbar" aria-label="Contact rapide"><a class="c" href="{TEL}">{ico("phone")}Appeler</a><a class="w" href="{WA}" target="_blank" rel="noopener">{ico("wa")}WhatsApp</a><a href="{P_CONT}#devis">{ico("doc")}Devis</a></nav>
<script src="main.js" defer></script>
</body>
</html>
'''

def page_hero(page, crumb, kick, h1, lead, btns=True):
    b = f'<div class="btns"><a class="btn p" href="{P_CONT}#devis">{ico("doc")}Demander un devis</a><a class="btn o" href="{TEL}">{ico("phone")}{PHONE_DISPLAY}</a></div>' if btns else ""
    return f'''<section class="page-hero"><div class="wrap"><nav class="crumb" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a> › {crumb}</nav>
<span class="kick">{kick}</span><h1>{h1}</h1><p class="lead">{lead}</p>{b}</div></section>'''

def faq_html(items): return "".join(f'<details class="q"><summary>{q}</summary><div>{a}</div></details>' for q,a in items)
def faq_ld(items): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}
def head_c(kick, h2, lead=""):
    return f'<div class="center rv"><span class="kick">{kick}</span><h2>{h2}</h2><hr class="rule">' + (f'<p class="lead">{lead}</p>' if lead else "") + '</div>'

CAR_SVG = '''<svg class="car" viewBox="0 0 1200 420" aria-hidden="true"><defs><linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a42"/><stop offset=".55" stop-color="#16161a"/><stop offset="1" stop-color="#0a0a0c"/></linearGradient><linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e8323c" stop-opacity="0"/><stop offset=".5" stop-color="#e8323c" stop-opacity=".9"/><stop offset="1" stop-color="#e8323c" stop-opacity="0"/></linearGradient></defs>
<path d="M60 300c10-40 60-62 140-74l170-26c70-50 160-104 290-108 120-4 220 30 320 92l90 16c60 12 80 40 84 80v36c0 12-8 20-20 20h-70a80 80 0 0 0-158 0H330a80 80 0 0 0-158 0H90c-24 0-36-14-30-36z" fill="url(#cg)" stroke="#4a4a54" stroke-width="2"/>
<path d="M400 200c70-46 150-86 262-88 100-2 180 26 250 74z" fill="#0d0d10" stroke="#3a3a42" stroke-width="2"/><path d="M650 114l-20 86" stroke="#3a3a42" stroke-width="6"/>
<path d="M120 262h1000" stroke="url(#gl)" stroke-width="3"/>
<circle cx="251" cy="340" r="66" fill="#0b0b0d" stroke="#3a3a42" stroke-width="10"/><circle cx="251" cy="340" r="30" fill="none" stroke="#e8323c" stroke-width="4"/>
<circle cx="945" cy="340" r="66" fill="#0b0b0d" stroke="#3a3a42" stroke-width="10"/><circle cx="945" cy="340" r="30" fill="none" stroke="#e8323c" stroke-width="4"/>
<path d="M1100 250l50 6" stroke="#e8323c" stroke-width="6" stroke-linecap="round"/></svg>'''

FAQ_HOME = [
 ("Où faire une reprogrammation moteur à Ajaccio ?","Perf&Diag réalise la reprogrammation moteur à Ajaccio, avec lecture et sauvegarde du fichier d'origine avant toute modification. Le véhicule peut être remis d'origine à tout moment."),
 ("Quelle solution pour un défaut AdBlue à Ajaccio ?","Message « Démarrage impossible dans X km » ? Perf&Diag diagnostique tout le circuit AdBlue (capteurs NOx, pompe, injecteur, réservoir chauffant), répare la pièce en cause et réinitialise le système. N'attendez pas que le compteur arrive à zéro."),
 ("Mon FAP est colmaté, que faire ?","Diagnostic du capteur de pression différentielle, régénération forcée par l'outil de diagnostic, nettoyage du filtre ou remplacement si nécessaire. Le FAP retrouve son fonctionnement normal et le véhicule passe le contrôle technique."),
 ("Peut-on monter un calculateur d'occasion sur ma voiture ?","Oui dans la plupart des cas : on clone les données de votre ancien calculateur (BSI, BCM, ECU, EZS Mercedes…) dans la pièce d'occasion pour qu'elle reconnaisse vos clés et votre véhicule, sans passer par la concession."),
 ("J'ai perdu toutes mes clés, est-ce possible de refaire une clé ?","Oui, pour un grand nombre de modèles : nouvelle clé programmée sur l'antidémarrage, même sans clé d'origine, directement sur place en Corse-du-Sud."),
 ("Vous déplacez-vous en Corse-du-Sud ?","Oui : Ajaccio, Porticcio, Propriano, Sartène, Porto-Vecchio et toute la Corse-du-Sud, chez vous ou directement au garage."),
]

def page_index():
    h = head(P_HOME,"Reprogrammation moteur, AdBlue, diagnostic auto à Ajaccio | Perf&Diag",
      "Perf&Diag, centre technique automobile à Ajaccio : reprogrammation moteur, solution AdBlue, FAP et EGR, diagnostic électronique, clonage de calculateurs, codage et clés. Corse-du-Sud.",[faq_ld(FAQ_HOME)])
    pillars = [(P_PERF,"gauge","Performance","Reprogrammation moteur sur mesure : plus de couple, plus d'agrément."),
               (P_ANTI,"leaf","Antipollution","Solution AdBlue, solution FAP, solution EGR : diagnostic, nettoyage et réparation durables."),
               (P_ELEC,"chip","Électronique","Diagnostic constructeur, clonage de calculateurs, codage et télécodage, activation d'options."),
               (P_CLES,"key","Clés et antidémarrage","Double de clé, perte totale, télécommandes et dépannage antidémarrage.")]
    cards = "".join(f'<a class="card rv" href="{u}"><div class="ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p><span class="more">Découvrir →</span></a>' for u,i,t,d in pillars)
    symp = [(P_ANTI+"#adblue","drop","Défaut AdBlue","« Démarrage impossible dans X km »"),(P_ANTI+"#fap","cloud","FAP colmaté","Perte de puissance, régénérations ratées"),(P_ELEC,"warn","Voyant moteur allumé","Mode dégradé, voyant airbag, ABS, ESP"),(P_ELEC+"#calculateurs","bolt","Ne démarre plus","Antidémarrage, BSI, calculateur HS"),(P_CLES,"key","Clé perdue ou HS","Double, perte totale, télécommande"),(P_ELEC+"#airbag","shield","Voyant airbag après un choc","Calculateur crash airbag à réparer")]
    sy = "".join(f'<a href="{u}">{ico(i)}<p style="margin:0"><b>{t}</b><span>{d}</span></p></a>' for u,i,t,d in symp)
    return h + f'''
<section class="hero"><div class="wrap">
<div class="hgrid"><div class="htxt">
<span class="badge">{ico("pin")}Électronique et performance à Ajaccio</span>
<h1>Libérez le potentiel de votre <em>moteur</em></h1>
<p class="lead"><b style="color:#fff">Voyant allumé ? Clé perdue ? Perte de puissance ?</b> Perf&amp;Diag a la solution : reprogrammation, antipollution, diagnostic, calculateurs et clés. Matériel de pointe, intervention rapide, devis gratuit.</p>
<div class="btns"><a class="btn p" href="{TEL}">{ico("phone")}Appeler</a><a class="btn wa" href="{WA}" target="_blank" rel="noopener">{ico("wa")}WhatsApp</a></div>
</div><div class="hart"><img src="img/logo-perfdiag.webp" width="720" height="592" alt="Logo Perf&amp;Diag, électronique automobile" fetchpriority="high"></div></div>
<div class="picker" id="picker" role="group" aria-labelledby="pk-t">
<h2 id="pk-t">{ico("car")}Indiquez votre véhicule</h2>
<p>Indiquez votre véhicule, on vous répond sur WhatsApp avec les prestations possibles et un devis gratuit.</p>
<div class="pgrid">
<div><label class="flab" for="v-modele">Votre véhicule</label><input id="v-modele" type="text" maxlength="120" autocomplete="off" placeholder="Ex. : Peugeot 308 1.6 HDi 2015"></div>
<div><label class="flab" for="v-plaque">Immatriculation (facultatif)</label><input id="v-plaque" type="text" maxlength="12" autocomplete="off" placeholder="AB-123-CD"></div>
<div class="go"><span id="v-msg" role="status">Réponse personnalisée sur WhatsApp, devis gratuit.</span><a class="btn wa" id="v-go" href="{WA}" target="_blank" rel="noopener">{ico("doc")}Demander un devis</a></div>
</div></div>
<ul class="trust"><li>{ico("truck")}Déplacement en Corse-du-Sud</li><li>{ico("car")}Toutes marques</li><li>{ico("tool")}Partenaire des garages</li></ul>
</div></section>

<section class="band"><div class="wrap">
{head_c("Nos domaines d'expertise","Un seul <em>spécialiste</em> pour votre véhicule","Quatre métiers techniques, expliqués simplement, pour trouver la vraie panne et vous éviter une facture de concession quand une autre solution existe.")}
<div class="grid3" style="margin-top:44px">{cards}</div>
</div></section>

<section class="band alt"><div class="wrap">
{head_c("Diagnostic rapide","Votre voiture vous fait <em>ça</em> ?","Les problèmes les plus fréquents à Ajaccio et en Corse-du-Sud. Ils se règlent souvent sans pièce neuve.")}
<div class="symp" style="margin-top:40px">{sy}</div>
</div></section>

<section class="band"><div class="wrap grid2">
<div class="aud rv"><span class="kick">Particuliers</span><h3>Panne, voyant, clé perdue, envie de performance ?</h3>
<ul class="ticks"><li>Diagnostic précis avant toute réparation</li><li>Solution moins chère que la concession quand c'est possible</li><li>Intervention chez vous, au travail ou sur un lieu de rendez-vous</li><li>Devis clair avant de commencer</li></ul>
<a class="btn p" href="{P_CONT}#devis">Demander un devis</a></div>
<div class="aud pro rv"><span class="kick">Garages et professionnels</span><h3>Sous-traitez l'électronique et la programmation</h3>
<ul class="ticks"><li>Diagnostic avancé, codage, programmation</li><li>Intervention directement dans votre garage</li><li>Clonage de calculateurs et clés pour vos clients</li><li>Préparation électronique des véhicules d'occasion</li></ul>
<a class="btn o" href="{P_PRO}">Espace Pros</a></div>
</div></section>

<section class="band alt"><div class="wrap">
{head_c("Rendez-vous","Comment ça se <em>passe</em>")}
<div class="steps" style="margin-top:40px">
<div class="step rv"><h3>Contact</h3><p>Téléphone, WhatsApp ou formulaire, avec la plaque ou le modèle du véhicule et le problème.</p></div>
<div class="step rv"><h3>Premier avis</h3><p>Je vous dis ce qui est faisable, comment, et à quel prix.</p></div>
<div class="step rv"><h3>Intervention</h3><p>Je me déplace jusqu'au véhicule, à Ajaccio ou en Corse-du-Sud, avec le matériel adapté à la marque.</p></div>
<div class="step rv"><h3>Contrôle final</h3><p>Essai, effacement des défauts et explications sur ce qui a été fait.</p></div>
</div></div></section>

<section class="band"><div class="wrap">
<span class="kick">Zone d'intervention</span><h2>Ajaccio et toute la <em>Corse-du-Sud</em></h2><hr class="rule">
<p class="lead">Intervention mobile : je me déplace dans tout le 2A, chez les particuliers comme dans les garages.</p>
<ul class="cities">{"".join(f"<li>{c}</li>" for c in CITIES)}</ul>
</div></section>

<section class="band alt"><div class="wrap" style="max-width:900px">
{head_c("FAQ","Questions <em>fréquentes</em>")}
<div style="margin-top:36px">{faq_html(FAQ_HOME)}</div>
</div></section>
{cta()}
''' + foot()

def page_perf():
    faq = [("La reprogrammation est-elle réversible ?","Oui. Le fichier d'origine de votre calculateur est lu et sauvegardé avant toute modification : on peut remettre le véhicule d'origine à tout moment."),
           ("La reprogrammation abîme-t-elle le moteur ?","Le fichier est adapté à votre moteur en restant dans les tolérances mécaniques. Un diagnostic complet est fait avant, pour ne pas reprogrammer un moteur qui a déjà un défaut."),
           ("Faut-il prévenir son assurance ?","Oui. Toute modification de puissance doit être déclarée à votre assureur. Perf&Diag vous remet le détail de l'intervention.")]
    steps = [("save","Analyse et sauvegarde","Connexion à la prise diagnostic (OBD) ou directement au calculateur, lecture et sauvegarde de la cartographie d'origine pour un retour à l'origine possible à tout moment."),
             ("sliders","Optimisation sur mesure","Ajustement des paramètres de votre fichier d'origine (pression de turbo, injection, avance) spécifiquement pour votre moteur, de manière fiable et précise."),
             ("fuel","Agrément et économie","Plus de couple à bas régime, des reprises plus franches et des dépassements plus sûrs. En conduite souple, la consommation peut aussi baisser sur les moteurs diesel (éco-tuning).")]
    cards = "".join(f'<div class="card rv"><div class="ico">{ico(i)}</div><h3>{n}. {t}</h3><p>{d}</p></div>' for n,(i,t,d) in enumerate(steps,1))
    return head(P_PERF,"Reprogrammation moteur à Ajaccio | Perf&Diag",
       "Reprogrammation moteur Stage 1 sur mesure à Ajaccio : plus de couple et d'agrément, éco-tuning. Diesel et essence, toutes marques, Corse-du-Sud.",[faq_ld(faq),crumbs_ld(P_PERF,"Reprogrammation moteur")]) + page_hero(
       P_PERF,"Reprogrammation moteur","Notre expertise moteur","Reprogrammation moteur <em>Stage 1</em> à Ajaccio",
       "La reprogrammation moteur Stage 1 consiste à optimiser le logiciel de votre calculateur (ECU) pour exploiter le vrai potentiel de votre véhicule, en respectant les tolérances du constructeur.") + f'''
<section class="band"><div class="wrap">{head_c("La méthode","Qu'est-ce que la <em>reprogrammation</em> ?")}<div class="grid3" style="margin-top:44px">{cards}</div></div></section>
<section class="band alt"><div class="wrap grid2">
<div class="rv"><span class="kick">Pour qui ?</span><h2>Diesel, essence, <em>utilitaires</em></h2><ul class="ticks"><li>Citadines, berlines, SUV et 4x4</li><li>Utilitaires et véhicules de travail chargés</li><li>Camping-cars et véhicules tractant une remorque</li><li>Toutes marques : Peugeot, Renault, Volkswagen, Audi, BMW, Mercedes, Fiat, Ford…</li></ul></div>
<div class="card rv"><h3>Avant toute reprogrammation</h3><ul class="ticks"><li>Diagnostic complet et lecture des défauts</li><li>Contrôle de l'état du moteur et de l'antipollution</li><li>Sauvegarde du fichier d'origine</li><li>Essai routier après intervention</li></ul><p class="fix"><b>Bon à savoir :</b> une modification de puissance doit être déclarée à votre assureur.</p></div>
</div></section>
<section class="band"><div class="wrap" style="max-width:900px">{head_c("FAQ","Reprogrammation : vos <em>questions</em>")}<div style="margin-top:36px">{faq_html(faq)}</div></div></section>
{cta("Votre moteur peut-il être optimisé ?","Indiquez la marque, le modèle et la motorisation : je vous réponds avec ce qui est possible et un devis.")}
''' + foot()

def page_anti():
    items = [("fap","cloud","Solution FAP","Filtre à particules",
       "Le FAP s'encrasse sur les petits trajets urbains : perte de puissance, surconsommation et modes dégradés à répétition.",
       "Diagnostic du capteur de pression différentielle et des sondes, régénération forcée par l'outil de diagnostic, nettoyage du filtre et, si besoin, remplacement. Le FAP retrouve un fonctionnement normal durablement."),
      ("egr","cycle","Solution EGR","Vanne de recirculation des gaz",
       "La vanne EGR renvoie une partie des gaz d'échappement vers l'admission. Avec le temps : calamine, moteur étouffé, voyant qui revient.",
       "Diagnostic de la vanne et de son circuit, décalaminage et nettoyage, remplacement si elle est grippée, puis apprentissage de la nouvelle vanne avec l'outil de diagnostic."),
      ("adblue","drop","Solution AdBlue","Système SCR",
       "Les pannes d'AdBlue touchent beaucoup de véhicules récents : pompe de réservoir fragile, injecteur grippé, capteur NOx et le fameux compte à rebours avant non-démarrage.",
       "Diagnostic complet du circuit AdBlue, contrôle des capteurs NOx, de la pompe, de l'injecteur et du chauffage, réparation de l'élément en cause et réinitialisation du système. Le compte à rebours disparaît, le véhicule redémarre normalement.")]
    cards = "".join(f'<article class="card rv" id="{a}"><div class="ico">{ico(i)}</div><h3>{t}</h3><span class="sub">({s})</span><p>{p}</p><div class="fix"><b>Notre solution :</b> {sol}</div></article>' for a,i,t,s,p,sol in items)
    faq = [("Mon voyant AdBlue indique « Démarrage impossible dans 500 km », que faire ?","Prenez rendez-vous tout de suite : une fois le compteur à zéro, le véhicule ne redémarre plus. La panne vient souvent d'un capteur NOx, de la pompe ou de l'injecteur AdBlue, que Perf&Diag diagnostique et répare à Ajaccio."),
           ("Faut-il remplacer le FAP quand il est colmaté ?","Pas forcément. Souvent, une régénération forcée ou un nettoyage suffit, après avoir trouvé pourquoi il s'est encrassé (capteur, injecteur, EGR, type de trajets).")]
    return head(P_ANTI,"Solution AdBlue, FAP et EGR à Ajaccio | Perf&Diag",
       "Solution AdBlue, solution FAP et solution EGR à Ajaccio : diagnostic, nettoyage, réparation et réinitialisation. Défaut AdBlue, démarrage impossible, FAP colmaté : Perf&Diag, Corse-du-Sud.",[faq_ld(faq),crumbs_ld(P_ANTI,"Solutions antipollution")]) + page_hero(
       P_ANTI,"Antipollution","Solutions techniques avancées","Solutions <em>antipollution</em>",
       "Résolution durable des pannes récurrentes liées aux systèmes antipollution modernes : AdBlue, FAP et EGR, à Ajaccio et en Corse-du-Sud.") + f'''
<section class="band"><div class="wrap"><div class="grid3">{cards}</div>
</div></section>

<section class="band alt"><div class="wrap" style="max-width:900px">{head_c("FAQ","AdBlue, FAP, EGR : vos <em>questions</em>")}<div style="margin-top:36px">{faq_html(faq)}</div></div></section>
{cta("Défaut AdBlue ou FAP ?","N'attendez pas la panne : envoyez le message affiché au tableau de bord par WhatsApp, avec la plaque du véhicule.")}
''' + foot()

def page_elec():
    blocks = [("diagnostic","diag","Diagnostic constructeur avancé","Lecture, interprétation en temps réel et effacement des codes défauts avec des outils de diagnostic équivalents aux outils constructeurs. Véhicules récents sécurisés inclus (Fiat, Jeep, Mercedes, Peugeot, Citroën)."),
              ("calculateurs","clone","Clonage et réparation de calculateurs","Votre boîtier électronique (ECU, BSI, BCM, UCH, EZS Mercedes) est défectueux ou a pris l'eau ? On extrait ses données (antidémarrage, kilométrage, codage) pour les transférer dans un boîtier d'occasion sain, sans programmation en concession."),
              ("voyants","warn","Voyants et modes dégradés","Voyants airbag, ABS, ESP ou injection allumés ? Recherche de la panne physique ou logicielle précise (capteur, faisceau, masse, alimentation) pour la régler durablement et sortir le véhicule du mode dégradé."),
              ("codage","code","Codage et télécodage","Codage et adaptation des composants électroniques après remplacement (injecteurs, boîtiers, capteurs, phares, tableau de bord), activation d'options présentes sur le véhicule (affichages, confort, éclairage), apprentissages et mises à jour de calculateurs. Équipements d'origine comme l'autoradio inclus."),
              ("cles","key","Clés et antidémarrage","Double de clé, perte totale de clés, remplacement de télécommande et de coque, programmation de transpondeurs et cartes de démarrage, dépannage d'antidémarrage."),
              ("airbag","shield","Réparation calculateur crash airbag","Après un choc, le calculateur d'airbag garde les données de collision et bloque le voyant. Lecture, remise en état du calculateur et effacement des données de crash, après remplacement des éléments déclenchés, pour que le système de sécurité refonctionne."),
              ("batterie","bolt","Pannes électriques","Batterie qui se décharge, consommation parasite, défauts de communication entre calculateurs, problèmes d'éclairage, de lève-vitres ou de verrouillage.")]
    cards = "".join(f'<article class="card rv" id="{a}"><div class="row"><div class="ico">{ico(i)}</div><div><h3>{t}</h3><p>{d}</p></div></div></article>' for a,i,t,d in blocks)
    brands = ["Peugeot","Citroën","DS","Renault","Dacia","Fiat","Jeep","Alfa Romeo","Mercedes","BMW","Mini","Volkswagen","Audi","Seat","Skoda","Ford","Opel","Toyota","Nissan","Kia","Hyundai","Volvo","Land Rover"]
    faq = [("Pouvez-vous monter un calculateur d'occasion sur ma voiture ?","Oui dans la plupart des cas. On lit les données de votre ancien calculateur et on les écrit dans la pièce d'occasion, qui devient compatible avec vos clés et votre véhicule."),
           ("Pouvez-vous activer des options sur ma voiture ?","Oui, quand l'équipement est présent sur le véhicule : affichages, fonctions de confort, éclairage, aides à la conduite. Le codage se fait sur place, sans passage en concession."),
           ("Faites-vous les doubles de clé à Ajaccio ?","Oui : double de clé, clé de secours et perte totale de clés, sur place en Corse-du-Sud. Prévoyez la carte grise et une pièce d'identité.")]
    return head(P_ELEC,"Diagnostic électronique, calculateurs, codage et clés à Ajaccio | Perf&Diag",
       "Diagnostic électronique toutes marques à Ajaccio : clonage de calculateurs BSI, BCM, ECU, EZS, réparation calculateur airbag, codage et télécodage, activation d'options, double de clé et antidémarrage. Intervention mobile en Corse-du-Sud.",[faq_ld(faq),crumbs_ld(P_ELEC,"Électronique")]) + page_hero(
       P_ELEC,"Électronique","Ingénierie et systèmes embarqués","Expertise <em>électronique</em> automobile",
       "Diagnostic constructeur, calculateurs, codage et clés : tout ce qui touche à l'électronique de votre véhicule, toutes marques, à Ajaccio et en Corse-du-Sud.") + f'''
<section class="band"><div class="wrap"><div class="grid2">{cards}</div></div></section>
<section class="band alt"><div class="wrap">{head_c("Compatibilité","Marques prises en <em>charge</em>","Liste non exhaustive : demandez pour votre modèle.")}<ul class="brands" style="justify-content:center;margin-top:32px">{"".join(f"<li>{b}</li>" for b in brands)}</ul></div></section>
<section class="band"><div class="wrap" style="max-width:900px">{head_c("FAQ","Électronique : vos <em>questions</em>")}<div style="margin-top:36px">{faq_html(faq)}</div></div></section>
{cta()}
''' + foot()

def page_cles():
    wa = f"https://wa.me/{WHATSAPP}?text=" + urllib.parse.quote("Bonjour Perf&Diag, j'ai besoin d'une clé de voiture.\nVéhicule (marque, modèle, année) : \nClés qui fonctionnent encore : \nCommune : ")
    devis = f"{P_CONT}?service=" + urllib.parse.quote("Clé / antidémarrage", safe="") + "#devis"
    faq = [("Où faire un double de clé de voiture à Ajaccio ?","Perf&Diag programme des doubles de clé à Ajaccio et en Corse-du-Sud, selon la compatibilité du véhicule. L'intervention se fait sur rendez-vous, à côté de votre voiture : chez vous, à votre travail ou sur un lieu convenu ensemble."),
           ("J'ai perdu toutes mes clés de voiture, est-ce possible d'en refaire une ?","Oui, pour un grand nombre de modèles, même sans clé d'origine. Envoyez la marque, le modèle et l'année : je vous dis si c'est faisable sur votre véhicule avant de me déplacer."),
           ("Quels papiers faut-il préparer ?","La carte grise du véhicule et une pièce d'identité. C'est une sécurité pour vous : une clé n'est programmée que pour le propriétaire du véhicule ou une personne qu'il a autorisée."),
           ("Ma télécommande ne marche plus, faut-il changer la clé ?","Pas toujours. Commencez par la pile. Si la voiture démarre mais ne s'ouvre plus à distance, le problème vient souvent de la télécommande ou de sa coque, pas de l'antidémarrage."),
           ("Combien coûte un double de clé ?","Le prix dépend du modèle, du type de clé et du nombre de clés qui fonctionnent encore. Le devis est gratuit et vous l'avez avant l'intervention.")]
    items = [("key","Double de clé","Il ne vous reste qu'une seule clé ? Faites programmer un double pendant qu'elle fonctionne encore : c'est plus simple qu'après une perte totale."),
             ("radio","Clé et télécommande","Programmation de clés à transpondeur, de télécommandes et de cartes de démarrage. Remplacement de la télécommande ou de la coque abîmée."),
             ("warn","Perte totale de clés","Plus aucune clé ? Pour un grand nombre de modèles, une nouvelle clé peut être programmée sur l'antidémarrage, même sans clé d'origine."),
             ("shield","Dépannage antidémarrage","Voyant clé allumé, clé non reconnue, moteur qui ne démarre plus : je recherche si la panne vient de la clé, de l'antenne ou du calculateur.")]
    cards = "".join(f'<div class="card rv"><div class="ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i,t,d in items)
    service = {"@context":"https://schema.org","@type":"Service","name":"Double de clé et programmation de clé de voiture à Ajaccio","serviceType":"Programmation de clé de voiture","url":f"{SITE_URL}/{P_CLES}","provider":{"@id":SITE_URL+"/#entreprise"},"areaServed":{"@type":"AdministrativeArea","name":"Corse-du-Sud"}}
    hero = page_hero(P_CLES,"Clés de voiture","Clés et antidémarrage","Clé de voiture à <em>Ajaccio</em>",
       "Double de clé, clé perdue, télécommande en panne ou antidémarrage bloqué : je programme votre clé sur place, à Ajaccio et en Corse-du-Sud, selon la compatibilité du véhicule.", False).replace("</div></section>",
       f'<div class="btns"><a class="btn wa" href="{wa}" target="_blank" rel="noopener">{ico("wa")}Devis sur WhatsApp</a><a class="btn o" href="{TEL}">{ico("phone")}{PHONE_DISPLAY}</a></div></div></section>')
    return head(P_CLES,"Double de clé voiture à Ajaccio, clé perdue | Perf&Diag",
       "Double de clé de voiture à Ajaccio, clé perdue, télécommande, antidémarrage : programmation sur place selon le véhicule, partout en Corse-du-Sud. Devis gratuit.",[service,faq_ld(faq),crumbs_ld(P_CLES,"Clés de voiture")]) + hero + f'''
<section class="band"><div class="wrap">{head_c("Mes prestations","Double, perte ou <em>panne</em> de clé")}<div class="grid2" style="margin-top:44px">{cards}</div></div></section>
<section class="band alt"><div class="wrap grid2" style="align-items:center">
<figure class="job rv" style="margin:0 auto;width:100%;max-width:440px"><div class="shot"><div class="ph"><img class="p90" src="img/realisations/double-cle-smart-fortwo-ajaccio.webp" width="693" height="1200" alt="Double de clé Smart Fortwo programmé par Perf&amp;Diag à Ajaccio" loading="lazy" decoding="async"></div></div><figcaption class="t"><span class="k">Réalisation</span><p>Double de clé programmé sur place pour une Smart Fortwo.</p></figcaption></figure>
<div class="rv"><span class="kick">À préparer</span><h2>Pour un devis <em>rapide</em></h2><ul class="ticks"><li>La marque, le modèle et l'année du véhicule, ou sa plaque</li><li>Le nombre de clés qui fonctionnent encore</li><li>Une photo de votre clé, si vous en avez une</li><li>Ce que fait la voiture : elle s'ouvre, elle démarre, un voyant s'allume</li><li>La commune où se trouve le véhicule</li></ul><p class="fix"><b>Le jour du rendez-vous :</b> prévoyez la carte grise et une pièce d'identité.</p><p style="margin-top:24px"><a class="btn p" href="{devis}">{ico("doc")}Demander un devis</a></p></div>
</div></section>
<section class="band"><div class="wrap">{head_c("Rendez-vous","Comment ça se <em>passe</em>")}
<div class="steps" style="margin-top:40px"><div class="step rv"><h3>Contact</h3><p>Vous m'envoyez le modèle du véhicule et votre problème par téléphone ou WhatsApp.</p></div><div class="step rv"><h3>Compatibilité</h3><p>Je vérifie ce qui est possible sur votre véhicule et je vous fais un devis gratuit.</p></div><div class="step rv"><h3>Programmation</h3><p>Je viens jusqu'à la voiture et je programme la clé sur place.</p></div><div class="step rv"><h3>Essai</h3><p>On teste ensemble l'ouverture, la fermeture et le démarrage avec chaque clé.</p></div></div>
<p class="lead" style="margin-top:36px">Je me déplace à {", ".join(CITIES[:-1])}, {CITIES[-1]} et dans toute la Corse-du-Sud, tous les jours de 9h à 19h30, sur rendez-vous.</p>
<p>Vous êtes garagiste ou vendeur de véhicules d'occasion ? <a href="{P_PRO}">Voir l'espace pros</a>. Un autre voyant ou une panne électronique ? <a href="{P_ELEC}">Voir le diagnostic électronique</a>.</p></div></section>
<section class="band alt"><div class="wrap" style="max-width:900px">{head_c("FAQ","Clés de voiture : vos <em>questions</em>")}<div style="margin-top:36px">{faq_html(faq)}</div></div></section>
{cta("Besoin d'une clé ?","Envoyez le modèle de votre véhicule et une photo de votre clé : je vous réponds avec ce qui est possible et un devis gratuit.",wa)}
''' + foot()

def page_pro():
    adv = [("truck","Je viens à votre atelier","Déplacement à Ajaccio et en Corse-du-Sud : le véhicule reste sur votre pont."),("chip","Le matériel que vous n'avez pas","Outils de diagnostic avancés et programmateurs pour les véhicules sécurisés et les calculateurs."),("euro","Vous gardez votre client","Vous facturez votre client, je vous facture la prestation. Aucun contact direct sans votre accord."),("clock","Réactivité","Réponse rapide pour ne pas immobiliser vos véhicules plus longtemps que nécessaire.")]
    who = [("Garages mécaniques","Pannes électroniques introuvables, codage d'injecteurs, apprentissages, calculateurs à remplacer, reprogrammation."),("Carrossiers","Calibrations et codages après remplacement de pièces, effacement des défauts airbags et capteurs après choc."),("Négociants et vendeurs VO","Préparation électronique avant la vente : défauts, voyants, clés manquantes, codages, AdBlue."),("Dépanneurs et loueurs","Doubles de clés, perte totale, véhicules immobilisés par l'antidémarrage.")]
    return head(P_PRO,"Espace Pros : sous-traitance électronique pour garages en Corse-du-Sud | Perf&Diag",
       "Garages, carrossiers, négociants VO en Corse-du-Sud : sous-traitez diagnostic avancé, codage, programmation de calculateurs, clés et AdBlue à Perf&Diag, Ajaccio.",[crumbs_ld(P_PRO,"Espace Pros")]) + page_hero(
       P_PRO,"Espace Pros","Partenariat B2B","Votre partenaire <em>électronique</em>",
       "Garages, carrossiers et vendeurs de véhicules d'occasion : confiez-moi la partie électronique et programmation que vous ne faites pas en interne. Vous gardez la relation client, je m'occupe de la technique.", False) + f'''
<section class="band"><div class="wrap"><div class="btns" style="margin-bottom:48px"><a class="btn p" href="{P_CONT}?pro=1#devis">Proposer un partenariat</a><a class="btn wa" href="{WA}" target="_blank" rel="noopener">{ico("wa")}WhatsApp pro</a></div>
<div class="grid2">{"".join(f'<div class="card rv"><div class="row"><div class="ico">{ico(i)}</div><div><h3>{t}</h3><p>{d}</p></div></div></div>' for i,t,d in adv)}</div></div></section>
<section class="band alt"><div class="wrap">{head_c("Pour qui ?","Les pros de l'<em>auto</em> en Corse-du-Sud")}
<div class="grid2" style="margin-top:40px">{"".join(f'<div class="aud rv"><h3>{t}</h3><p style="color:var(--mute);margin:0">{d}</p></div>' for t,d in who)}</div></div></section>
<section class="band"><div class="wrap">{head_c("Le partenariat","Comment ça <em>marche</em>")}
<div class="steps" style="margin-top:40px"><div class="step rv"><h3>Premier contact</h3><p>On fait connaissance et on voit vos besoins habituels.</p></div><div class="step rv"><h3>Le dossier</h3><p>Plaque, symptômes et codes défauts par WhatsApp.</p></div><div class="step rv"><h3>Intervention</h3><p>Dans votre garage, au créneau convenu.</p></div><div class="step rv"><h3>Facture pro</h3><p>À votre nom, avec des tarifs partenaires.</p></div></div></div></section>
{cta("Travaillons ensemble","Un appel suffit pour mettre en place un partenariat avec votre garage.")}
''' + foot()

def page_real():
    D = "img/realisations/"
    # (catégorie, étiquette, titre, texte, [(fichier, largeur, hauteur, alt, libellé avant/après)])
    jobs = [
     ("cles","Clés","Double de clé Smart Fortwo","Clé supplémentaire programmée sur l'antidémarrage, sur place.",
      [("double-cle-smart-fortwo-ajaccio",693,1200,"Double de clé Smart Fortwo programmé par Perf&Diag à Ajaccio","","p90")]),
     ("adblue","Antipollution","Intervention électronique AdBlue","Utilitaire Peugeot / Citroën, calculateur moteur Delphi, intervention par la prise OBD.",
      [("intervention-adblue-utilitaire-peugeot-citroen-ajaccio",900,1200,"Intervention électronique AdBlue sur un utilitaire Peugeot Citroën à Ajaccio","")]),
     ("adblue","Antipollution","Intervention FAP","Message « Défaut moteur : arrêtez le véhicule » avant, tableau de bord sans défaut après.",
      [("voyant-defaut-moteur-avant-intervention-fap-ajaccio",1200,900,"Voyant défaut moteur allumé avant intervention FAP à Ajaccio","Avant"),
       ("tableau-de-bord-apres-intervention-fap-ajaccio",1200,900,"Tableau de bord sans défaut moteur après intervention FAP à Ajaccio","Après")]),
     ("adblue","Antipollution","Intervention FAP BMW X5","Lecture et écriture du calculateur moteur Bosch par la prise OBD.",
      [("intervention-fap-bmw-x5-ajaccio",900,1200,"Intervention FAP sur BMW X5, calculateur Bosch, Ajaccio","")]),
     ("perf","Performance","Reprogrammation Stage 1 Maserati Ghibli","Optimisation du calculateur moteur pour plus de puissance et de couple.",
      [("reprogrammation-stage-1-maserati-ghibli-ajaccio",684,1200,"Reprogrammation moteur Stage 1 d'une Maserati Ghibli à Ajaccio","","p75")]),
     ("adblue","Antipollution","Intervention FAP Mercedes Classe A","Intervention sur le calculateur moteur par la prise OBD.",
      [("intervention-fap-mercedes-classe-a-ajaccio",683,1200,"Intervention FAP sur Mercedes Classe A en Corse-du-Sud","")]),
    ]
    def img(f,w,h,alt,lab,pos=""):
        sty = f' class="{pos}"' if pos else ''  # recadrage vertical (CSS, pas de style inline : CSP)
        tag = f'<em>{lab}</em>' if lab else ''
        return f'<div class="ph{" after" if lab=="Après" else ""}">{tag}<img src="{D}{f}.webp" width="{w}" height="{h}" alt="{html.escape(alt)}" loading="lazy" decoding="async"{sty}></div>'
    cards = "".join(f'<article class="job rv" data-c="{c}"><div class="{"ba" if len(ims)>1 else "shot"}">{"".join(img(*i) for i in ims)}</div><div class="t"><span class="k">{k}</span><h3>{t}</h3><p>{d}</p></div></article>' for c,k,t,d,ims in jobs)
    f = [("all","Tout"),("perf","Performance"),("adblue","Antipollution"),("cles","Clés")]
    return head(P_REAL,"Réalisations en photos à Ajaccio | Perf&Diag",
       "Interventions Perf&Diag à Ajaccio et en Corse-du-Sud en photos : reprogrammation Stage 1, interventions AdBlue et FAP, double de clé.",[crumbs_ld(P_REAL,"Réalisations")]) + page_hero(
       P_REAL,"Réalisations","En photos","Nos <em>réalisations</em>","Quelques interventions sur moteurs, systèmes antipollution et clés, à Ajaccio et en Corse-du-Sud.", False) + f'''
<section class="band"><div class="wrap">
<div class="filters" role="group" aria-label="Filtrer les réalisations">{"".join(f'<button type="button" data-f="{a}" aria-pressed="{str(a=="all").lower()}">{t}</button>' for a,t in f)}</div>
<div class="gal">{cards}</div>
</div></section>
{cta()}
''' + foot()

def page_contact():
    opts = ["Reprogrammation moteur","Solution AdBlue","Solution FAP","Solution EGR","Diagnostic / voyant allumé","Calculateur (clonage, programmation)","Calculateur airbag (crash)","Codage / activation d'options","Clé / antidémarrage","Partenariat garage / pro","Autre"]
    return head(P_CONT,"Devis et rendez-vous : Perf&Diag Ajaccio | 07 76 71 25 95",
       "Demandez un devis ou un rendez-vous à Perf&Diag, Ajaccio : reprogrammation, AdBlue, FAP, diagnostic, calculateurs, clés. Téléphone, WhatsApp, e-mail. Corse-du-Sud.",[crumbs_ld(P_CONT,"Contact et devis")]) + f'''
<section class="band" style="padding-top:64px"><div class="wrap">
<nav class="crumb" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a> › Rendez-vous</nav>
<div class="cbox" id="devis">
<div class="side">
<img class="clogo" src="img/logo-perfdiag.webp" width="720" height="592" alt="Logo Perf&amp;Diag" loading="lazy">
<p style="color:var(--mute);margin-top:12px">Votre centre technique de confiance en Corse.</p>
<ul class="cinfo">
<li>{ico("pin")}<p style="margin:0"><b>Intervention mobile</b><span>Ajaccio et toute la Corse-du-Sud, à domicile ou sur rendez-vous</span></p></li>
<li>{ico("clock")}<p style="margin:0">{HOURS_TXT}<span>Sur rendez-vous uniquement</span></p></li>
<li>{ico("mail")}<p style="margin:0"><a href="mailto:{EMAIL}">{EMAIL}</a></p></li>
<li>{ico("phone")}<p style="margin:0"><a href="{TEL}">{PHONE_DISPLAY}</a><span>Appel ou <a href="{WA}" target="_blank" rel="noopener" style="color:var(--red2)">WhatsApp</a></span></p></li>
<li>{ico("chip")}<p style="margin:0"><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @perfndiag</a><br><a href="{TIKTOK}" target="_blank" rel="noopener">TikTok @perndiag</a><span>Contact en message privé</span></p></li>
</ul>
<a class="btn o avis" href="{GOOGLE_AVIS}" target="_blank" rel="noopener">{ico("star")}Laisser un avis Google</a>
<p class="foot">{ico("shield")}Je me déplace jusqu'à votre véhicule dans toute la Corse-du-Sud.</p>
</div>
<div>
<h1 style="font-size:clamp(24px,3vw,34px)">Demande de devis / RDV</h1>
<p style="color:var(--mute);margin-bottom:28px">Remplissez le formulaire : votre demande est préparée et envoyée par WhatsApp ou e-mail, pour une réponse rapide avec une proposition détaillée.</p>
<form class="devis" id="f" novalidate>
<div class="full seg" role="radiogroup" aria-label="Vous êtes"><label><input type="radio" name="type" value="Particulier" checked> Particulier</label><label><input type="radio" name="type" value="Professionnel" id="tpro"> Garage / pro</label></div>
<div><label class="flab" for="nom">Nom / prénom *</label><input id="nom" name="nom" autocomplete="name" maxlength="80" required placeholder="Ex : Jean Rossi"></div>
<div><label class="flab" for="tel">Téléphone *</label><input id="tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" maxlength="20" required placeholder="Ex : 06 12 34 56 78"></div>
<div><label class="flab" for="plaque">Immatriculation</label><input id="plaque" name="plaque" class="plate" placeholder="AA-123-AA" maxlength="12" autocomplete="off"></div>
<div><label class="flab" for="modele">Marque / modèle / année</label><input id="modele" name="modele" maxlength="120" placeholder="Ex : Golf 7 2.0 TDI 150"></div>
<div class="full"><label class="flab" for="besoin">Prestation souhaitée *</label><select id="besoin" name="besoin">{"".join(f'<option value="{o}">{o}</option>' for o in opts)}</select></div>
<div class="full"><label class="flab" for="msg">Détails de votre demande</label><textarea id="msg" name="msg" maxlength="600" placeholder="Symptômes, message affiché au tableau de bord, voyant…"></textarea></div>
<div class="full"><label class="flab" for="lieu">Commune (pour un déplacement)</label><input id="lieu" name="lieu" maxlength="60" placeholder="Ex : Porticcio"></div>
<div class="hp" aria-hidden="true"><label for="site">Ne pas remplir</label><input id="site" name="site" tabindex="-1" autocomplete="off"></div>
<p class="full" id="err" role="alert"></p>
<div class="full"><button class="btn p" type="submit" style="width:100%">Envoyer ma demande {ico("doc")}</button></div>
</form>
<div id="sent" aria-live="polite"><h3>Votre demande est prête</h3><p style="color:var(--mute)">Choisissez comment l'envoyer :</p><div class="btns"><a class="btn wa" id="sw" href="#" target="_blank" rel="noopener">{ico("wa")}Par WhatsApp</a><a class="btn o" id="sm" href="#">{ico("mail")}Par e-mail</a></div></div>
<p style="color:var(--mute);font-size:13px;margin-top:20px">Vos informations servent uniquement à répondre à votre demande. <a href="{P_ML}#donnees">Confidentialité</a></p>
</div></div></div></section>
''' + foot()

def page_ml():
    return head(P_ML,"Mentions légales et confidentialité | Perf&Diag Ajaccio","Mentions légales et politique de confidentialité du site Perf&Diag, Ajaccio.") + page_hero(P_ML,"Mentions légales","Informations","Mentions <em>légales</em>","",False) + f'''
<section class="band"><div class="wrap" style="max-width:820px">
<h3>Éditeur du site</h3><p>Perf&amp;Diag (forme juridique à compléter)<br>Activité mobile, Ajaccio (Corse-du-Sud)<br>SIREN : 999 625 692 · SIRET : 999 625 692 00010<br>Téléphone : {PHONE_DISPLAY} · E-mail : {EMAIL}<br>Directeur de la publication : à compléter</p>
<h3>Hébergement</h3><p>Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis (cloudflare.com, +1 650 319 8930).</p>
<h3 id="donnees">Données personnelles</h3><p>Le site n'enregistre aucune donnée sur un serveur et n'utilise aucun cookie publicitaire. Les informations du formulaire (nom, téléphone, véhicule) vous sont présentées pour être envoyées par WhatsApp ou e-mail : elles servent uniquement à répondre à votre demande et ne sont ni cédées ni revendues. Vous pouvez demander leur suppression à {EMAIL}.</p>
<h3>Propriété intellectuelle</h3><p>Les textes et photos de ce site appartiennent à Perf&amp;Diag. Les marques automobiles citées appartiennent à leurs propriétaires et sont mentionnées à titre de compatibilité.</p>
</div></section>
''' + foot()

_PAGES_RE = "reprogrammation-moteur-ajaccio|solution-adblue-fap-egr-ajaccio|diagnostic-electronique-ajaccio|espace-pros|realisations|contact|mentions-legales|cle-voiture-ajaccio"
def clean_urls(s):
    """Cloudflare Pages sert /contact (et redirige /contact.html) : liens et URL sans .html."""
    import re
    s = re.sub(r'(https://perfndiag\.com/)index\.html', r'\1', s)
    s = re.sub(r'(https://perfndiag\.com/)(' + _PAGES_RE + r')\.html', r'\1\2', s)
    s = re.sub(r'href="index\.html', 'href="/', s)
    s = re.sub(r'href="(' + _PAGES_RE + r')\.html', r'href="/\1', s)
    return s

PAGES = {P_HOME:page_index,P_PERF:page_perf,P_ANTI:page_anti,P_ELEC:page_elec,P_CLES:page_cles,P_PRO:page_pro,P_REAL:page_real,P_CONT:page_contact,P_ML:page_ml}
# Pages modifiées à la main par Bilal : ne plus les régénérer
MANUAL = {P_HOME, P_ANTI, P_ELEC, P_REAL}  # pages éditées à la main par Bilal
PRIO = {P_HOME:"1.0",P_PERF:"0.9",P_ANTI:"0.9",P_ELEC:"0.9",P_CLES:"0.9",P_PRO:"0.7",P_REAL:"0.6",P_CONT:"0.8",P_ML:"0.2"}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        if name in MANUAL: continue
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh: fh.write(clean_urls(fn()))
    with open(os.path.join(OUT,"robots.txt"),"w") as fh:
        fh.write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    with open(os.path.join(OUT,"sitemap.xml"),"w") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{SITE_URL}/{'' if n==P_HOME else n[:-5]}</loc><priority>{PRIO[n]}</priority></url>\n" for n in PAGES) + "</urlset>\n")
    print("OK", list(PAGES))
