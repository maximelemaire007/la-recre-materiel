# Couvertures pour Procreate

Un fichier PSD par couverture, avec des calques séparés, à ouvrir dans Procreate sur la tablette.

## Les fichiers

| Fichier | Calques |
|---|---|
| `01-damier-rose.psd` | Illustration, Texte |
| `02-bonshommes-sourires.psd` | Illustration, Texte |
| `03-fleurs.psd` | Illustration, Texte |
| `04-bol-de-cereales.psd` | Illustration, Texte |
| `05-rayures-vert-et-rose.psd` | Illustration, Texte |
| `06-boule-disco.psd` | Illustration, Texte |
| `07-vagues.psd` | Illustration, Texte |
| `08-endos-beige-logo.psd` | Illustration (fond beige), Logo |
| `03-fleurs-version-1.png` | Image seule, sans calques : la version 1 de Fleurs, pour dessiner par-dessus (2775 × 3675 px, 300 ppp, 5 Mo) |
| `03-fleurs-version-1-encadre.png` | La même image avec un cadre noir autour du dessin des fleurs, pour ne pas dépasser |
| `03-fleurs-dessinee-sans-cadre.png` | La version redessinée à la main dans Procreate, cadre noir retiré (1510 × 2000 px, taille reçue) |
| `03-fleurs-dessinee-haute-resolution.png` | La même en haute résolution pour l'impression : agrandie 4 fois par Canva puis ramenée à 2775 × 3675 px (300 ppp), avec le titre d'origine bien net |
| `03-fleurs-cadre-seul.png` | Le cadre noir seul, sur fond transparent, à importer comme calque qu'on peut cacher ensuite |

- Format : 2775 × 3675 px à 300 ppp, soit 9,25 × 12,25 po.
- Ce format comprend le fond perdu : 0,125 po de chaque côté sera coupé. Garde le texte et les éléments importants à au moins 0,5 po du bord.
- Le calque **Texte** contient le titre seul, sur fond transparent. Tu peux le déplacer, le recolorer ou le cacher sans toucher au dessin.
- Le texte est en pixels : il n'est plus modifiable comme du texte. Pour changer un mot, efface-le et récris-le avec l'outil « Ajouter du texte » de Procreate, ou dessine-le à la main.

## Ouvrir un fichier dans Procreate

1. Enregistre le fichier `.psd` dans l'app **Fichiers** de la tablette.
2. Dans Procreate, ouvre la **Galerie** et touche **Importer**, en haut à droite.
3. Choisis le fichier `.psd`. Les calques apparaissent séparément dans le panneau des calques.

## Après les modifications

1. Touche la clé (**Actions**), puis **Partager**.
2. Choisis le format :
   - **PSD** pour garder les calques et pouvoir me renvoyer le fichier ;
   - **PDF** ou **PNG** pour l'imprimeur.
3. Garde la taille du canevas telle quelle, pour conserver le fond perdu et les 300 ppp.

## Refaire les fichiers

Les PSD sont lourds (2 à 76 Mo) et ne sont pas enregistrés dans le dépôt. Pour les refaire à partir des maquettes :

```
cd ../maquettes && python3 calques-procreate.py
```

## Couverture Jardin propre, prête pour l'impression

| Fichier | Contenu |
|---|---|
| `03-fleurs-couverture-propre-lettre-600ppp.png` | La couverture Jardin en format Lettre (5100 × 6600 px, 600 ppp). Faite à partir de `03-fleurs-dessinee-sans-cadre.png`, agrandie sans intelligence artificielle, bords du bloc de fleurs nettoyés, fond crème #FCF9F3, titre manuscrit vert « agenda 2027-2028 » |
| `03-fleurs-endos-lettre-600ppp.png` | L'endos assorti : fond crème #FCF9F3, logo La Récré en bas (5100 × 6600 px, 600 ppp) |

Ne pas utiliser `03-fleurs-dessinee-haute-resolution.png` ni l'image de la couverture dans Canva : l'agrandissement IA de Canva y a ajouté des défauts.

