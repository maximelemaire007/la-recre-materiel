# Liens Canva : Multiplications par 1 chiffre (2e cycle)

Dossier Canva (avec les additions et soustractions) : https://www.canva.com/folder/FAHaoOSrpjA

| Design | Pages | Lien d'édition |
|---|---|---|
| Fiches « Multiplications par 1 chiffre » (Lettre) | 4 | https://www.canva.com/design/DAHcfI2g-Jc/edit |

Le design est une copie du cahier « Additions et soustractions à 3 chiffres » (DAHany1nwUE), qui n'a pas été modifié : on garde le bandeau, « Nom » et « Date », la consigne, les numéros dans les cercles, le logo et le pied de page.

- Pages 1 et 2 : troisième année (2 chiffres × 1 chiffre; 3 chiffres × 1 chiffre).
- Pages 3 et 4 : quatrième année (3 chiffres × 1 chiffre, une retenue; deux retenues).
- Mise en page (version 2, selon l'exemple de la créatrice) : 12 cadres, chacun avec la multiplication posée sans grille (× et trait du produit) et un grand tableau c | d | u. Pas de numéros. Les cadres sont une image transparente (`dessins/grilles.png`, mediaId MAHcfG4mE_g) posée sur toute la page.
- Les nombres sont dans 3 zones de texte par page (une par colonne de cadres, alignées à droite, police scolaire du cahier des additions, taille 32, interligne 36 px pour rester alignée sur le × et la ligne du produit), donc modifiables dans Canva. `dessins/donnees.py` contient les 48 multiplications et vérifie les produits (tous sous 1000).

## Fichiers
- `plan.md` : le plan validé.
- `fiches-multiplications-1-chiffre.pdf` : les 4 pages (Lettre).
- `dessins/grilles.py` : génère `grilles.png` et `grilles.svg`.
