# Régler l'impression

Partez du profil **0.20mm Standard** et ne changez qu'un réglage à la fois.

## Choisir le filament

| Filament | Pour quoi faire | Par l'AMS ? | À savoir |
|---|---|---|---|
| **PLA** | Décoration, prototypes, premiers essais | Oui | Se ramollit avant 60 °C : ouvrez la porte et bloquez-la avec la cale |
| **PETG** | Pièces utiles, un peu plus résistantes à la chaleur | Oui | Se ramollit entre 60 et 80 °C : ouvrez la porte avec la cale si le plateau dépasse 60 °C |
| **TPU** | Pièces souples | Non, sauf « TPU pour AMS » | À charger depuis le porte-bobine externe |

> [!NOTE]
> Pourquoi ouvrir la porte ? Machine fermée, la chaleur du plateau s'accumule. Elle peut ramollir le filament avant la buse et provoquer un bouchage ou des déformations.

### Les filaments interdits

| Filament | Au fablab | Pourquoi |
|---|---|---|
| **ABS et ASA** | **Interdit** | Ils dégagent du styrène et des particules ultrafines. Le filtre de la machine et la hotte ne suffisent pas à garantir un air sain |
| **Carbone** (PLA-CF, PETG-CF…) | **Interdit pour l'instant** | Il est abrasif : il faut une buse et des engrenages en acier trempé |
| **Bois** (PLA bois) | **Interdit pour l'instant** | Il contient de la poudre de bois : il sera autorisé avec la nouvelle buse |

Ces autocollants sont sur le côté droit de la machine :

<div class="cards" markdown="1">
<div markdown="1">

![Autocollant : ABS et ASA interdits](images/sticker-abs-asa.svg)

</div>
<div markdown="1">

![Autocollant : carbone et bois interdits](images/sticker-carbone-bois.svg)

</div>
</div>

## Les cinq réglages à connaître

<div class="cards" markdown="1">
<div markdown="1">

### Hauteur de couche

![Onglet Qualité, hauteur de couche encadrée](images/detail-qualite.png)

0,2 mm convient presque toujours. Pour en changer, choisissez plutôt un autre profil : 0,12 mm est plus fin mais plus long, 0,28 mm est plus rapide.

</div>
<div markdown="1">

### Parois

![Onglet Résistance, nombre de parois encadré](images/detail-parois.png)

2 par défaut. Augmentez ce nombre pour une pièce qui doit résister.

</div>
<div markdown="1">

### Remplissage

![Onglet Résistance, densité et motif de remplissage encadrés](images/detail-remplissage.png)

15 % suffit pour un objet courant. **Grille** est simple et rapide, **Gyroïde** soutient bien dans toutes les directions.

</div>
<div markdown="1">

### Bordure

![Onglet Autre, type de bordure encadré](images/detail-bordure.png)

Une fine semelle qui aide la pièce à tenir. Laissez **Auto**, ou choisissez **Bordure extérieure uniquement** pour une pièce haute et étroite.

</div>
<div markdown="1">

### Supports

![Onglet Supports, trois réglages encadrés](images/detail-supports.png)

À activer si une partie est dans le vide. Gardez le type **Arborescents (auto)**, proposé par défaut. **Sur plateau uniquement** : les supports partent du plateau, jamais de la pièce.

</div>
<div markdown="1">

### S'y retrouver

- **Texte orange** : le réglage a été modifié. La flèche à côté rétablit la valeur d'origine.
- **Besoin d'une explication ?** Laissez la souris sur le nom d'un réglage.
- **Global / Objets** : réglez tout le plateau, ou un seul objet.

</div>
</div>

## Je veux… donc je règle…

| Je veux | Onglet | Réglage |
|---|---|---|
| Une surface plus fine | Choix du profil | **0.12mm Fine** |
| Une pièce solide | Choix du profil | **0.20mm Strength** : 6 parois et 25 % de remplissage |
| Imprimer plus vite | Choix du profil | **0.28mm Extra Draft** |
| Imprimer une partie dans le vide | Supports | Activer les supports |
| Une pièce qui ne se décolle pas | Autre | Bordure extérieure uniquement |

En vidéo (2 min chacune, en anglais) : [filaments](https://www.youtube.com/watch?v=4W4vczKsiX8), [qualité](https://www.youtube.com/watch?v=ZH9xqdQYXsI), [résistance](https://www.youtube.com/watch?v=FRLympzHsWY), [supports](https://www.youtube.com/watch?v=1QJ2UKDamzc), [autres réglages](https://www.youtube.com/watch?v=EHZtnnQLtGs). Pour tout savoir : [les paramètres sur le wiki](https://wiki.bambulab.com/fr/bambu-studio/parameter).
