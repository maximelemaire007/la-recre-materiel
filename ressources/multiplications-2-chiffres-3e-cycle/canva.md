# Liens Canva : Multiplications par 2 chiffres (3e cycle)

Dossier Canva du projet : https://www.canva.com/folder/FAHcfsl1ct8 (« Multiplications par 2 chiffres – 3e cycle »)

| Design | Pages | Lien d'édition |
|---|---|---|
| Fiches « Multiplications par 2 chiffres » (Lettre), premier jet | 4 | https://www.canva.com/design/DAHcfjAgEfI/edit |

Le design est une copie des fiches du 2e cycle (DAHcfI2g-Jc), qui n'ont pas été modifiées.

- Premier jet selon le plan proposé (pas encore validé) : 9 exercices par page, sans cases grises, « troisième cycle » dans le bandeau.
- Cadres : image transparente `dessins/grilles.png` (mediaId MAHcfnKSkxE), avec le × et deux traits par exercice.
- Nombres : 3 zones de texte par page (une par colonne), police scolaire, taille 31. Canva arrondit l'interligne à 34 px (mesuré dans le PDF) : `grilles.py` utilise cette mesure pour que le × et les traits tombent sur les bonnes lignes.

## Fichiers
- `plan.md` : le plan à valider.
- `fiches-multiplications-2-chiffres.pdf` : le premier jet (4 pages).
- `dessins/donnees.py` : tire et classe les multiplications.
- `dessins/grilles.py` : génère les cadres.
