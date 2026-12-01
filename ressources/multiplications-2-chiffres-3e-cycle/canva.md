# Liens Canva : Multiplications par 2 chiffres (3e cycle)

Dossier Canva du projet : https://www.canva.com/folder/FAHcfsl1ct8 (« Multiplications par 2 chiffres – 3e cycle »)

| Design | Pages | Lien d'édition |
|---|---|---|
| Fiches « Multiplications par deux chiffres » (Lettre), version finale de la créatrice | 4 | https://www.canva.com/design/DAHcfjAgEfI/edit |
| Corrigé (copie des fiches : tout en noir, réponses en rouge) | 4 | https://www.canva.com/design/DAHcgJ6Q9Do/edit |
| Aperçu boutique (1080 × 1350) | 1 | https://www.canva.com/design/DAHcg5G0Qvs/edit |
| Version intermédiaire (16 cases sans bandeau), remplacée : peut être supprimée | 4 | https://www.canva.com/design/DAHcf9NUIOM/edit |

Les fiches sont une copie de la page 1 du design de la créatrice « Exercices multiplication/division à un chiffre » (DAGbwR_RxUY), qui n'a pas été modifié.

- La page 1 a été copiée 3 fois (DAHcfwqBtw0, DAHcfwFDjP8, DAHcf2OB8So). Chaque copie a été remplie, puis ajoutée au design principal. Ces 3 copies de travail peuvent être supprimées.
- Dans chaque case, seuls le multiplicande et le multiplicateur ont changé, avec le même nombre de chiffres : l'alignement du modèle est donc conservé. La case de l'exemple (167 × 21, en couleurs) est identique sur les 4 pages.
- Petite correction : le multiplicateur de la 2e rangée, 1re colonne, était décalé de 2,7 px vers la droite dans le modèle. Il est maintenant aligné sur les autres.
- `dessins/canva_ids.py` donne les identifiants des zones de texte des 15 cases et génère les modifications de chaque page à partir de `donnees.py`.

## Version finale (créatrice)
La créatrice a refait la mise en page dans DAHcfjAgEfI : bandeau « MULTIPLICATIONS / par deux chiffres », « Nom » et « Date », consigne, 16 cases (la 1re est un exemple « ex : » en couleurs), logo, pied de page et numéro de page. Exemples : 123 × 21 (page 1), 167 × 21 (pages 2 et 4), 437 × 53 (page 3). Consigne de la page 1 : « Il n'y a pas de retenue. »

## Corrigé
Copie de la version finale avec, par-dessus chaque page, une image transparente (`dessins/corrige-p1.png` à `corrige-p4.png`; mediaId MAHcgy5r1i4, MAHcgySydOM, MAHcg4CERLc, MAHcg2Y7ZyA), en Quicksand gras.
Choix de la créatrice : tout est en noir (retenues, produits partiels, retenues de l'addition), sauf la réponse (produit final), en rouge. La case de l'exemple a été mise aux mêmes couleurs dans le corrigé seulement; les fiches gardent l'exemple en couleurs.
`dessins/corrige.py` lit les multiplications et la position des chiffres dans le PDF des fiches, puis calcule tout. Il faut le relancer si les nombres ou la mise en page changent.

## Aperçu boutique
Copie de l'aperçu du 2e cycle (DAHcfXEYmpA, non modifié) : « CONSOLIDATION - MATH », « multiplication par deux chiffres », « 3e cycle », « 4 feuilles graduées / 5e ou 6e année », le savoir essentiel, « Exemple en couleurs et corrigé inclus ». Les deux pages montrées sont la page 3 (derrière) et la page 2 (devant), exportées de DAHcfjAgEfI.

## Fichiers
- `apercus/apercu-boutique.png` : l'aperçu boutique (1080 × 1350).
- `plan.md` : le plan et les décisions.
- `fiches-multiplications-2-chiffres.pdf` : les 4 pages (Lettre), version finale.
- `corrige-multiplications-2-chiffres.pdf` : le corrigé (4 pages).
- `dessins/corrige.py` : génère les calques du corrigé.
- `dessins/donnees.py` : tire et classe les multiplications.
- `dessins/canva_ids.py` : identifiants Canva et modifications par page.
- `dessins/grilles.py`, `grilles.png`, `grilles.svg` : cadres du premier jet (remplacé).
