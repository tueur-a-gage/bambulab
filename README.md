# Imprimer avec la Bambu Lab P1S

Guide pratique en français pour les utilisateurs d'un fablab : préparer la Bambu Lab P1S, régler une impression dans Bambu Studio et récupérer sa pièce. Les chapitres sont écrits en Markdown, puis convertis en site web et en PDF.

Rédigé pour Bambu Studio 2.9.2.65. Guide indépendant, non affilié à Bambu Lab.

## Lire le guide

- **PDF** : dans le dossier [`pdf/`](pdf/), mis à jour automatiquement.
- **Site web** : <https://tueur-a-gage.github.io/bambulab/>
- **Autocollants** : [à imprimer et à coller sur la machine](pdf/autocollants-p1s.pdf).

Ce qu'il reste à faire : [issues du projet](https://github.com/tueur-a-gage/bambulab/issues).

## Avancement

- [x] 0. Accueil, parcours et sécurité
- [x] 1. Découvrir la P1S (photos à ajouter)
- [x] 2. Préparer la machine (photos à ajouter)
- [x] 3. Prendre en main Bambu Studio
- [x] 4. Préparer le modèle
- [x] 5. Régler l'impression
- [x] 6. Trancher et imprimer (photos à ajouter)
- [x] 7. Entretien et dépannage (photos à ajouter)
- [x] 8. Aller plus loin

## Générer le guide

Il faut Python 3.12 et Chrome, Chromium ou Edge. Sous WSL, le navigateur installé dans Windows convient.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py            # site et PDF
.venv/bin/python build.py --no-pdf   # site seul
```

Le résultat est dans `dist/site/`. Si le navigateur n'est pas trouvé, indiquez son chemin dans la variable `BROWSER_BIN`.

## Modifier le guide

| Élément | Emplacement |
|---|---|
| Chapitres | `docs/NN-nom.md`, dans l'ordre des numéros |
| Liens utiles, à la fin du chapitre 8 | `TIPS.md` (un lien par ligne) |
| Images | `docs/images/` (une photo absente est remplacée par un cadre « Photo à venir ») |
| Bulles numérotées | `docs/annotations/<nom de l'image>.yml` |
| Titre, version, nombre maximal de pages | `docs/guide.yml` |
| Charte graphique | `themes/atelier.css` |
| Autocollants (A5, deux par feuille A4) | `docs/images/sticker-*.svg` |

Les bulles sont ajoutées à la génération, l'image d'origine reste intacte. Les positions sont en pourcentage de la largeur et de la hauteur :

```yaml
pins:            # bulles 1, 2, 3...
  - [12.5, 30]
  - [48, 6]
zones:           # cadres : gauche, haut, largeur, hauteur
  - [0, 10, 25, 40]
```

Pour afficher la légende avec les mêmes pastilles, placez `{: .steps }` sur la ligne qui suit la liste numérotée.

## Publication

À chaque push, [GitHub Actions](.github/workflows/build.yml) génère le site et le PDF, puis commite le PDF s'il a changé. Le site est déployé depuis la branche par défaut. Faites un `git pull` avant de reprendre le travail, pour récupérer le commit du PDF.

À faire une fois dans le dépôt GitHub : **Settings > Pages > Source : GitHub Actions**.

Le site est statique : pour l'héberger avec nginx, copiez le contenu de `dist/site/` dans le dossier servi.

## Licences

- **Scripts, styles et CI** : [GPL-3.0](LICENSE), version 3 ou ultérieure.
- **Contenu du guide** (textes, images, PDF) : [CC BY-SA 4.0](LICENSE-CONTENT).
- **Police Source Sans 3** : [SIL Open Font License 1.1](themes/fonts/OFL.txt).
