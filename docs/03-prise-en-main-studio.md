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
3. **Sync info** : récupère les filaments chargés dans l'AMS, mais pas la buse.
4. **Buse** : diamètre 0.4, débit Standard. À vérifier vous-même, la P1S ne détecte pas sa buse.
5. **Filament** : celui qui est réellement chargé.
6. **Profil** : 0.20mm Standard convient à la plupart des pièces.
{: .steps }

</div>

> [!NOTE]
> Le profil affiche « @BBL X1C » : c'est normal, la P1S utilise les mêmes profils que la X1C.

## Se déplacer dans la vue

| Action                    | Souris                                    |
|---------------------------|-------------------------------------------|
| Tourner autour du plateau | Clic gauche maintenu, en dehors du modèle |
| Déplacer la vue           | Clic droit maintenu                       |
| Zoomer                    | Molette                                   |

La P1S n'est pas dans la liste ? Choisissez « Sélectionner/Retirer des imprimantes » en bas du menu. Pour lier l'imprimante et l'AMS, suivez la [vidéo de l'épisode 1](https://www.youtube.com/watch?v=AdHUVQiVeDI) (2 min, en anglais).
