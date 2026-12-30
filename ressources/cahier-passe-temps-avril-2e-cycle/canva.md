# Liens Canva : Cahier passe-temps d'avril (2e cycle)

Dossier Canva « Cahier passe-temps d'avril – 2e cycle » : FAHfLHc3BgE

| Design | Pages | Lien d'édition |
|---|---|---|
| Cahier passe-temps d'avril – 2e cycle | 11 | https://www.canva.com/d/NCJJ2CfH4EFTKci (design DAHfLJzdddI) |

Fait à partir d'une copie du cahier de mars (DAHdz7ejFP8), qui n'a pas été modifié. Mêmes pages, même style. Pas de corrigé : les solutions sont dans `plan.md`.

## Modifiable dans Canva
Tout le texte est en zones de texte Canva ordinaires, donc modifiable directement :
- titres, consignes et étiquettes du lexique ;
- grille des mots cachés : une zone de texte par colonne (12 lettres, une par ligne) ; la liste de mots est dans 4 zones de texte ;
- banque de mots, phrases en désordre, multiplications (une zone par colonne), calculs du message secret ;
- sudoku 6 × 6 : une zone de texte par colonne (une case vide = une espace) ;
- sudoku en images : chaque dessin est une image qu'on peut déplacer ou remplacer.
Toutes les illustrations sont des images ordinaires : clic droit → « Remplacer » pour en changer.
Si vous changez un jeu (grille, sudoku, message), pensez à revérifier la solution : `dessins/donnees.py` refait les vérifications.

## Pages
1. Couverture « mois d'avril ».
2. Mon lexique d'avril (12 mots : poisson d'avril, temps des sucres, pluie, printemps, Jour de la Terre, livre).
3. Les mots cachés d'avril.
4. Les familles de mots (noms, verbes, adjectifs).
5. Les phrases en désordre.
6. 5 à 7 écriture : 23 avril, Journée mondiale du livre (« Mon livre préféré est… »).
7. Multiplications des poissons.
8. Le message secret (VIVE LA TERRE) : 4 cases puis 2 + 5 cases.
9. Les sudokus d'avril (poisson, jonquille, parapluie, feuille d'érable) et sudoku 6 × 6.
10. Mandala des poissons.
11. Mandala du printemps.

## Illustrations
La génération d'images de Canva était limitée (quota atteint après un ou deux essais). Seules la couverture (MAHfLGECrec) et le poisson (MAHfLFKSl-M) sont des images générées dans Canva. Les autres sont des dessins au trait faits avec `dessins/illustrations.py` (SVG → PNG avec `dessins/rendu.js`), puis téléversés dans Canva :

arbre MAHfLBwqCww ; bottes MAHfLERyGL8 ; cabane à sucre MAHfLDPEilw ; chaudière MAHfLLgpc04 ; feuille d'érable MAHfLP5NWfo ; jonquille MAHfLN1nB_E ; livre MAHfLFUSCP0 ; mandala des poissons MAHfLObqI3Q ; mandala du printemps MAHfLISwQN4 ; parapluie MAHfLOvSQPo ; pile de livres MAHfLL5jINk ; bac de recyclage MAHfLNmi0vs ; Terre MAHfLE7m3p8 ; tire MAHfLAJaUP4.

Pour refaire un dessin : modifier `dessins/illustrations.py`, lancer `python3 -I illustrations.py` puis `node rendu.js` dans `dessins/`, et remplacer l'image dans Canva.

## Vérifications
- PDF : 11 pages, format Lettre, polices de la trousse (BlockW1G, Milky Matcha, Simple Handmade).
- Logo présent sur chaque page, noir et blanc, marges respectées.
- Aucune image de mars ne reste dans le cahier (lexique, décors, sudoku, mandalas remplacés).

## Fichiers
- `plan.md` : plan et solutions.
- `cahier-passe-temps-avril-2e-cycle.pdf` : 11 pages, Lettre.
- `dessins/donnees.py` : génère et vérifie la grille, les multiplications, le message et les sudokus.
- `dessins/illustrations.py`, `dessins/rendu.js`, `dessins/svg/`, `dessins/png/` : les dessins au trait.
