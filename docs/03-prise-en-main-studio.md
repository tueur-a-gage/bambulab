# Prendre en main Bambu Studio

Bambu Studio transforme un modèle 3D en instructions pour l'imprimante : on dit qu'il **tranche** le modèle, couche par couche.

## La fenêtre en un coup d'œil

![Fenêtre de Bambu Studio, onglet Préparation, avec cinq zones repérées](images/studio-preparation.png)

1. **Les onglets** : Préparation pour régler, Aperçu pour vérifier, Imprimante pour suivre.
2. **Le panneau de réglages** : machine, filament et qualité.
3. **La barre d'outils** : ajouter, tourner, redimensionner.
4. **Le plateau** : votre modèle, à l'échelle de la machine.
5. **Les boutons verts** : trancher, puis imprimer.
{: .steps }

## Vérifier les réglages de base, de haut en bas

<div class="split" markdown="1">

![Panneau de gauche de Bambu Studio, avec six réglages repérés](images/studio-panneau.png)

1. **Imprimante** : Bambu Lab P1S.
2. **Plaque** : Textured PEI Plate.
3. **Sync info** : récupère les filaments chargés dans l'AMS, mais pas la buse (détails plus bas).
4. **Buse** : diamètre 0.4, débit Standard. À vérifier vous-même, la P1S ne détecte pas sa buse.
5. **Filament** : celui qui est réellement chargé.
6. **Profil** : 0.20mm Standard convient à la plupart des pièces.
{: .steps }

</div>

> [!NOTE]
> Le profil affiche « @BBL X1C » : c'est normal, la P1S utilise les mêmes profils que la X1C.

## Synchroniser les filaments avec l'AMS

Il y a deux listes de filaments : celle du **projet** (ce que le modèle demande) et celle de l'**AMS** (ce qui est réellement chargé). **Sync info** les met d'accord. Vérifiez d'abord, dans l'onglet **Imprimante**, que le type de chaque emplacement de l'AMS est juste.

Si un objet est posé sur le plateau, Studio demande comment faire :

| | Mappage | Remplacement direct |
|---|---|---|
| **Principe** | Relie chaque filament du projet à une bobine **du même type**, puis de la couleur la plus proche | Efface la liste du projet et recopie celle de l'AMS, **dans l'ordre des emplacements** |
| **À choisir pour** | Un projet reçu avec ses filaments, une pièce en plusieurs couleurs | Votre propre pièce, en une seule matière |
| **Piège** | Sans bobine du même type, le filament reste « Non mappé » | Le filament n° 1 du projet devient la bobine A1, le n° 2 la bobine A2… même si la matière ne convient pas |

> [!TIP]
> Dans le doute, choisissez **Mappage**. Enregistrez une copie du projet avant : une fois la synchronisation faite, l'ancienne liste ne peut pas être restaurée.

### Ouvrir un projet qui a ses propres filaments

<div class="split" markdown="1">

![Fenêtre de synchronisation en mode Mappage, avec la correspondance des filaments](images/studio-synchro.png)

1. Cliquez sur **Sync info**, puis choisissez **Mappage**.
2. Sous **Correspondance des filaments**, lisez chaque ligne : à chaque filament du projet, sa bobine.
3. Une couleur ne va pas ? Cliquez sur la bobine proposée pour en choisir une autre du même type.
4. Une ligne indique **Non mappé** ? Cliquez sur **Annuler** et suivez la partie suivante.
5. Dans **Paramètres avancés**, décochez « Ajouter les filaments AMS inutilisés » pour garder une liste courte.
6. Comparez les deux aperçus, puis cliquez sur **Synchroniser maintenant**.
{: .steps }

</div>

**Plus simple pour une pièce d'une seule matière** : glissez le fichier .3mf dans la fenêtre et choisissez **Importer la géométrie uniquement**. Vous gardez vos filaments et vos réglages, mais vous perdez ceux du projet.

### Le projet demande du PLA, l'AMS contient du PETG (ou l'inverse)

Regardez d'abord dans quel cas vous êtes :

| Projet | AMS | Que faire |
|---|---|---|
| PLA et PETG | Les deux, dans un autre ordre | **Mappage** : il relie par type. Le remplacement direct inverserait les matières |
| Une seule matière | Seulement l'autre | Chargez la bonne bobine ou changez la matière du projet, comme ci-dessous |
| PLA et PETG | Une seule des deux | Chargez la bobine manquante. Sinon, passez toute la pièce dans la même matière |

> [!NOTE]
> Pourquoi certains projets mélangent-ils PLA et PETG ? Les deux collent mal ensemble : l'un sert d'**interface de support** à l'autre, avec une distance de 0 mm, et se détache facilement. Avec une seule matière et 0 mm, les supports resteraient soudés à la pièce.

La meilleure solution reste de **charger la matière prévue**. Sur la P1S, Studio refuse de relier un PLA à un PETG, même à la main : les températures sont différentes. Pour changer la matière du projet :

1. Demandez-vous si la pièce le supporte : le PLA se ramollit avant 60 °C, évitez-le près d'une source de chaleur ou dans une voiture.
2. Dans **Filaments de projet**, ouvrez la liste du filament à changer et choisissez la bobine sous **Filaments AMS**.
3. Recommencez pour chaque filament de l'ancienne matière.
4. Cliquez sur **Sync info**, puis **Mappage** : plus aucune ligne ne doit indiquer « Non mappé ».
5. Dans l'onglet **Supports**, si toute la pièce est maintenant dans une seule matière, remettez **Support/base d'interface** sur **Défaut** et la **Distance Z supérieure** à 0,2 mm.
6. Tranchez de nouveau et vérifiez l'aperçu.
7. Adaptez la porte : ouverte avec la cale pour le PLA seul, fermée dès qu'il y a du PETG.
{: .steps }

> [!WARNING]
> **Ne déclarez jamais un PETG comme du PLA** dans l'AMS pour contourner le blocage. La machine chaufferait à la mauvaise température : pièce fragile, buse bouchée ou filament qui coule.

Pour en savoir plus, en français : [les supports](https://wiki.bambulab.com/fr/software/bambu-studio/support), [PLA et PETG comme supports mutuels](https://wiki.bambulab.com/fr/filament-acc/filament/h2d-pla-and-petg-mutual-support) (écrit pour la H2D), [la synchronisation en vidéo](https://www.youtube.com/watch?v=kieSVyn-NwQ) (8 min).

## Se déplacer dans la vue

| Action                    | Souris                                    |
|---------------------------|-------------------------------------------|
| Tourner autour du plateau | Clic gauche maintenu, en dehors du modèle |
| Déplacer la vue           | Clic droit maintenu                       |
| Zoomer                    | Molette                                   |

La P1S n'est pas dans la liste ? Choisissez « Sélectionner/Retirer des imprimantes » en bas du menu. Pour lier l'imprimante et l'AMS, suivez la [vidéo de l'épisode 1](https://www.youtube.com/watch?v=AdHUVQiVeDI) (2 min, en anglais).
