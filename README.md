# perfndiag-site

Site vitrine de **Perf&Diag**, diagnostic électronique automobile à Ajaccio (Corse-du-Sud).

## Organisation

- `site/` : le site prêt à mettre en ligne (HTML + `style.css`, `sitemap.xml`, `robots.txt`). C'est ce dossier qu'on publie chez l'hébergeur.
- `site-src/build.py` : génère les pages HTML de `site/`. Les infos de contact (téléphone, WhatsApp, e-mail, adresse, domaine, réseaux) sont en haut du fichier.

## Modifier le site

1. Modifier `site-src/build.py` (textes ou infos de contact) ou `site/style.css` (design).
2. Relancer : `python3 site-src/build.py`
3. Commiter `site/` et `site-src/`.

## À compléter

Téléphone, e-mail, adresse de l'atelier, nom de domaine, horaires, réseaux sociaux, SIRET (mentions légales), photos des réalisations.
