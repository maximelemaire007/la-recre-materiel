# Maquettes de travail (agenda 2027-2028)

Ces fichiers servent à regénérer les aperçus du dossier `apercus/`. Ce ne sont pas les fichiers finaux, qui seront faits dans Canva.

- `covers.html` : la planche des 5 couvertures et de l'endos.
- `interieur.html` : les pages intérieures. Le paramètre `?s=` choisit la double page : 1 pour l'ouverture du mois, 2 pour la planification hebdomadaire, 3 pour la semaine.
- Les polices viennent de Google Fonts (licence libre) : Sacramento, Cormorant Garamond, Josefin Sans et Poppins.

Regénérer (Playwright requis) :

```bash
node shot.js "$PWD/covers.html" ../apercus/propositions-couvertures.png 1820 900 2
node shotq.js "$PWD/interieur.html?s=3" ../apercus/interieur-3-semaine.png 2
```
