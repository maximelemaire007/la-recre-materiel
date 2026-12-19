# Maquettes de travail (agenda 2027-2028)

Ces fichiers servent à regénérer les aperçus du dossier `apercus/`. Ce ne sont pas les fichiers finaux, qui seront faits dans Canva.

- `covers.html` : la planche des 5 couvertures et de l'endos.
- `couverture-cahier.html` : la couverture « agenda planificateur » sur feuille lignée avec petits dessins au trait (2 versions).
- `couverture-fleurs.html` : la couverture « AGENDA planificateur » à grandes fleurs roses et jaunes en aplats, titre en Gloock (Google Fonts, licence libre).
- `couverture-cereales.html` : la couverture « bol de céréales » (fond rose, style dessiné à la main), petites lettres-céréales qui écrivent AGENDA, PLANIFICATEUR 2027-2028 en dessous, en Fredoka (Google Fonts, licence libre). Version modifiable dans Canva (texte PLANIFICATEUR / 2027-2028 éditable, image 2700×3600) : https://www.canva.com/d/EhWKcqJhKSAONTm
- `couverture-cereales-endos.html` : l'endos de l'agenda, beige uni (#E8DCCB) avec le logo La Récré (`logo-la-recre.png`, exporté de Canva) centré en bas.
- `calques-procreate.py` (avec `calques-procreate.js`) : fabrique les PSD à calques pour Procreate dans `../procreate/`.
- `couverture-rayures.html` : la couverture à rayures tracées à la main, 2 versions rose vif et vert forêt, « agenda » manuscrit blanc en Meow Script (Google Fonts, licence libre) avec un sourire.
- `couverture-tuiles.html` : la couverture « tuiles de lettres » crème sur fond bleu pâle (AGENDA 2027 2028 PLANIFICATEUR), lettres en Mynerve (Google Fonts, licence libre).
- `couverture-disco.html` : la couverture « boule disco » dessinée à la main (tuiles lilas, rose, rouge, orange, vert sauge), AGENDA en arc, petites étoiles, en Fredoka.
- `couverture-vagues.html` : la couverture « vagues » en remous fluides bleu pâle, jaune beurre, orange pêche et rose (bandes dessinées sur un canvas), titre « agenda 2027-2028 » en bleu avec la même police que le damier rose (`shorelines.otf`, fichier local non versionné).
- `couverture-sourires.html` : la couverture à petits ronds souriants (jaune, rose, blanc, orange) sur fond beige pâle, titre manuscrit en Mynerve. Version « bonshommes sourires » modifiable dans Canva (textes agenda / 2027-2028 éditables, image 2700×3600) : https://www.canva.com/d/A4zN2948fhrzRQD
- `planche-couvertures.py` : assemble tous les aperçus de couvertures sur une seule planche (`apercus/toutes-les-couvertures.png`). Fond blanc. Rendre d’abord `covers.html` à l’échelle 2 sur fond blanc et sans ombre (commande en tête du script), puis : `python3 planche-couvertures.py <rendu-covers.png>`.
- `interieur.html` : les pages intérieures. Le paramètre `?s=` choisit la double page : 1 pour l'ouverture du mois, 2 pour la planification hebdomadaire, 3 pour la semaine.
- Les polices viennent de Google Fonts (licence libre) : Sacramento, Cormorant Garamond, Josefin Sans et Poppins.
- Le mot « agenda » utilise Shorelines Script Bold (`shorelines.otf`), une police commerciale : le fichier n'est pas versionné (.gitignore). Il faut le copier dans ce dossier pour que la maquette s'affiche correctement.
- La date « 2027-2028 » est un tracé vectoriel fait d'après l'étiquette fournie (`etiquette-rose.png`).

Regénérer (Playwright requis) :

```bash
node shot.js "$PWD/covers.html" ../apercus/propositions-couvertures.png 1820 900 2
node shotq.js "$PWD/interieur.html?s=3" ../apercus/interieur-3-semaine.png 2
```

Couverture #1 « Damier rose » modifiable dans Canva (damier en fond 2700×3600, pastille crème et textes agenda / 2027-2028 éditables) : https://www.canva.com/d/dsER2QWlWnkA-c-

Couverture « vagues au pinceau » (bleu pâle, corail, orange) sans texte, fond crème #F9F6EF, agrandie ×4 par Canva (3456×4608) : https://www.canva.com/d/ylwGWsG1SzpCyVe
