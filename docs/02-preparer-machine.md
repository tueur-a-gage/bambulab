# Préparer la machine

Deux minutes de préparation évitent la plupart des échecs.

## Avant chaque impression

- **Le plateau est vide** : aucune pièce ni morceau de plastique oublié, même sous la plaque.
- **La plaque est propre** : pas de traces de doigts ni de poussière. Sinon, suivez le [nettoyage de la plaque](07-entretien-depannage.md).
- **La goulotte arrière est dégagée** : jetez les déchets de purge accumulés.
- **Le bon filament est chargé**, en quantité suffisante.

## Poser la plaque

<div class="split" markdown="1">

![Plaque présentée contre les guides à l'arrière du plateau](images/plaque-pose.jpg)

1. Vérifiez que le plateau est froid et propre.
2. Tenez la plaque par les bords, sans toucher la surface.
3. Calez l'arrière de la plaque contre les guides.
4. Posez-la doucement : les aimants la plaquent.
5. Vérifiez qu'elle est bien à plat et ne dépasse pas.
{: .steps }

</div>

## Charger une bobine dans l'AMS

<div class="split" markdown="1">

![Filament inséré dans un emplacement de l'AMS](images/ams-chargement.jpg)

1. Ouvrez le couvercle et posez la bobine dans un emplacement libre.
2. Poussez le bouton de l'emplacement vers l'avant.
3. Insérez le bout du filament jusqu'à ce que l'AMS l'entraîne tout seul.
4. Refermez le couvercle : le filament craint l'humidité.
5. Dans Bambu Studio, cliquez sur **Sync info** et vérifiez le type et la couleur.
{: .steps }

</div>

Le voyant de chaque emplacement vous renseigne :

| Voyant               | Signification            | Puis-je retirer la bobine ?                |
|----------------------|--------------------------|--------------------------------------------|
| **Blanc fixe**       | Chargé, mais pas utilisé | Oui                                        |
| **Blanc clignotant** | En cours d'utilisation   | **Non**                                    |
| **Rouge**            | Problème possible        | Lisez le message et appelez un responsable |

**Pour retirer une bobine**, appuyez sur le bouton de l'emplacement, tirez doucement le filament et rembobinez-le.

> [!WARNING]
> Ne lâchez jamais le bout du filament : coincez-le dans le trou prévu sur la bobine. Un filament emmêlé bloque l'impression suivante.

## Charger le TPU sur le porte-bobine externe

Le TPU est trop souple pour l'AMS, sauf la version « TPU pour AMS ».

<div class="split" markdown="1">

![Menu de chargement du filament sur l'écran de la P1S](images/p1s-ecran-filament.jpg)

1. Posez la bobine sur le porte-bobine, à l'arrière.
2. Glissez le filament dans le tube jusqu'à l'extrudeur.
3. À l'écran, choisissez **Commandes**, puis **Charger**.
4. Une fois la buse chaude, poussez doucement le filament.
5. Il coule de la buse ? Choisissez **Terminé**. Sinon, **Réessayer**.
{: .steps }

</div>

Après l'impression, choisissez **Décharger**, attendez la coupe automatique, puis retirez le filament sans tarder.

Pour en savoir plus, en français : [charger un filament](https://wiki.bambulab.com/fr/p1/manual/loading-filament), [le remplacer](https://wiki.bambulab.com/fr/p1/manual/replacing-filament), [utiliser l'AMS](https://wiki.bambulab.com/fr/software/bambu-studio/use-ams-on-bambu-studio).
