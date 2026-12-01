# Multiplications par un nombre à 2 chiffres (3e cycle) : plan

## Savoir essentiel visé (PDA, mathématique)
> À l'aide de processus conventionnels, déterminer le produit d'un nombre naturel à 3 chiffres par un nombre naturel à 2 chiffres.

## Mise en page : le modèle de la créatrice
La créatrice a fourni son propre modèle, la page « Les multiplications à deux chiffres » de son design « Exercices multiplication/division à un chiffre ». On travaille sur une copie : l'original n'est pas modifié. Le modèle garde :
- le titre « Les multiplications à deux chiffres » ;
- 16 cases carrées (4 × 4) ;
- la police et la grosseur des chiffres ;
- dans chaque case, la multiplication posée avec le ×, le + devant le 2e produit partiel et deux traits ;
- la 1re case de chaque page, qui est l'exemple en couleurs (167 × 21) : les retenues et le 2 en bleu, le 1 et le 1er produit partiel (167) en rouge, le 2e produit partiel (3340) en bleu, la retenue de l'addition et le produit final (3507) en vert.

## Progression : 4 pages de 15 exercices (plus l'exemple)
Les nombres sont tirés et classés par programme (`dessins/donnees.py`). Aucun multiplicateur ne se termine par 0, et aucun n'a deux chiffres identiques (comme 22).

| Page | Contenu | Multiplications |
|---|---|---|
| 1 | Pas de retenue dans les produits partiels | 111 × 17, 313 × 13, 414 × 12, 221 × 43, 222 × 12, 111 × 68, 123 × 13, 112 × 24, 212 × 32, 112 × 43, 341 × 12, 232 × 31, 311 × 23, 323 × 13, 112 × 21 |
| 2 | Retenues, multiplicateur aux chiffres de 1 à 5 | 695 × 45, 871 × 54, 353 × 23, 499 × 13, 982 × 54, 436 × 43, 517 × 45, 292 × 51, 486 × 42, 186 × 41, 577 × 14, 416 × 32, 946 × 45, 579 × 12, 279 × 15 |
| 3 | Retenues, multiplicateur aux chiffres de 4 à 9 | 578 × 46, 262 × 75, 331 × 76, 482 × 58, 995 × 84, 486 × 85, 952 × 48, 619 × 57, 291 × 78, 939 × 64, 318 × 76, 989 × 86, 711 × 78, 299 × 67, 871 × 84 |
| 4 | Un zéro dans le multiplicande | 410 × 16, 308 × 46, 960 × 78, 605 × 16, 650 × 63, 307 × 72, 901 × 81, 570 × 98, 504 × 16, 620 × 52, 502 × 87, 901 × 45, 590 × 21, 206 × 39, 960 × 56 |

## À faire
- Le corrigé : retenues, produits partiels et produit final, avec les couleurs de l'exemple.
- L'aperçu boutique.

## Décisions de la créatrice
- Mise en page, police, grosseur des cases et exemple en couleurs : selon son modèle.
