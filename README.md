# perfndiag-site

Site vitrine de **Perf&Diag**, diagnostic électronique automobile à Ajaccio (Corse-du-Sud).

## Organisation

- `site/` : le site prêt à mettre en ligne (pages HTML, `style.css`, `main.js`, `sitemap.xml`, `robots.txt`, `_headers`). C'est ce dossier qu'on publie chez l'hébergeur (Netlify ou Cloudflare Pages : dossier de publication = `site`).
- `site/_headers` : en-têtes de sécurité HTTP (HTTPS forcé, CSP, anti-clickjacking), lus automatiquement par Netlify et Cloudflare Pages.
- `site-src/build.py` : génère les pages HTML de `site/`. Les infos de contact (téléphone, WhatsApp, e-mail, adresse, domaine, réseaux) sont en haut du fichier.

## Sélecteur de véhicule

Les véhicules sont dans `site/data/vehicules.json` : Marque > Modèle > Version > liste de motorisations.
Chaque motorisation : `[nom, énergie, ch d'origine, Nm d'origine, gain ch Stage 1, gain Nm Stage 1, prix]`.
Remplacer `null` par un nombre pour afficher le gain ou le prix (sinon « Sur devis »).

## Modifier le site

1. Modifier `site-src/build.py` (textes ou infos de contact) ou `site/style.css` (design).
2. Relancer : `python3 site-src/build.py`
3. Commiter `site/` et `site-src/`.

## À compléter

Adresse précise de l'atelier, nom de domaine définitif, Facebook éventuel, SIRET et hébergeur (mentions légales), photos des réalisations.
