# Liens Canva : Multiplications par 1 chiffre (2e cycle)

Dossier Canva du projet : https://www.canva.com/folder/FAHcfZ_hBTQ (« Multiplications par 1 chiffre – 2e cycle »)

| Design | Pages | Lien d'édition |
|---|---|---|
| Fiches « Multiplications par 1 chiffre » (Lettre) | 4 | https://www.canva.com/design/DAHcfI2g-Jc/edit |
| Corrigé (copie des fiches) | 4 | https://www.canva.com/design/DAHcfSxxMDQ/edit |
| Aperçu boutique (1080 × 1350) | 1 | https://www.canva.com/design/DAHcfXEYmpA/edit |

Le design est une copie du cahier « Additions et soustractions à 3 chiffres » (DAHany1nwUE), qui n'a pas été modifié : on garde le bandeau, « Nom » et « Date », la consigne, les numéros dans les cercles, le logo et le pied de page.

- Pages 1 et 2 : troisième année (2 chiffres × 1 chiffre; 3 chiffres × 1 chiffre).
- Pages 3 et 4 : quatrième année (3 chiffres × 1 chiffre, une retenue; deux retenues).
- Mise en page (version 2, selon l'exemple de la créatrice) : 12 cadres, chacun avec la multiplication posée sans grille (× et trait du produit) et un grand tableau c | d | u. Pas de numéros. Les cadres sont une image transparente (`dessins/grilles.png`, mediaId MAHcfG4mE_g) posée sur toute la page.
- Les nombres sont dans 3 zones de texte par page (une par colonne de cadres, alignées à droite, police scolaire du cahier des additions, taille 32, interligne 36 px pour rester alignée sur le × et la ligne du produit), donc modifiables dans Canva. `dessins/donnees.py` contient les 48 multiplications et vérifie les produits (tous sous 1000).

## Corrigé
Copie des fiches avec, par-dessus chaque page, une image transparente (`dessins/corrige-p1.png` à `corrige-p4.png`; mediaId MAHcfY4SEJU, MAHcfUiWYVk, MAHcfeQnar0, MAHcfR7CrdM) : les produits et les retenues en rouge, plus la mention « Corrigé ». Les tableaux de numération restent vides, puisque le dessin de chaque élève peut varier. `dessins/corrige.py` calcule les produits et les retenues et place chaque retenue au-dessus du bon chiffre (positions lues dans le PDF des fiches) : il faut le relancer si les nombres changent.

## Aperçu boutique
Copie de la page 1 de l'aperçu « Additions et soustractions à 4 chiffres » (DAHap8R1o-U, non modifié) : titre « MULTIPLICATIONS », « Par un nombre à 1 chiffre », « 2e cycle », « 48 calculs de multiplication », « avec un corrigé inclus ». Le + bleu est tourné de 45° pour faire un ×, et le − a été retiré. Les deux pages montrées sont la page 3 (quatrième année, derrière) et la page 1 (troisième année, devant).

## Fichiers
- `plan.md` : le plan validé.
- `fiches-multiplications-1-chiffre.pdf` : les 4 pages (Lettre).
- `apercus/apercu-boutique.png` : l'aperçu boutique (1080 × 1350).
- `corrige-multiplications-1-chiffre.pdf` : le corrigé (4 pages).
- `dessins/grilles.py` : génère `grilles.png` et `grilles.svg`.
- `dessins/corrige.py` : génère les calques du corrigé.
