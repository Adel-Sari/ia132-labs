# CONTEXTE
- **Langage et version** : Python 3.10+ (utilisation des annotations de type modernes `list[dict]`, `str | None`, `dict[str, int]`).
- **Fichier cible** : `facture.py` (fonction `calculer_facture`).
- **Conventions du projet** : Respect de PEP 8, docstrings et messages d'erreur rédigés en français.

# TÂCHE
Implémenter la fonction `calculer_facture(lignes: list[dict], code_promo: str | None = None) -> dict[str, int]` dans `facture.py` en respectant l'intégralité des règles métier définies dans #file:SPEC.md (`@SPEC.md`).

# CONTRAINTES
- **Types numériques** : Manipuler exclusivement des entiers représentant des cents (jamais de `float` pour les calculs financiers).
- **Arrondi** : Appliquer un arrondi **au cent le plus proche, la moitié vers le haut** (`ROUND_HALF_UP`, ex. `50,5 → 51`) pour chaque pourcentage (rabais, TPS à 5 %, TVQ à 9,975 % calculés séparément sur la base taxable). Ne pas utiliser la fonction native `round()` de Python qui arrondit au pair.
- **Dépendances** : Aucune dépendance externe autorisée (bibliothèque standard uniquement, par exemple le module `decimal`).
- **Validation et exceptions** : Lever une `ValueError` si la liste `lignes` est vide (`"Facture vide"`), si un prix est `< 0`, si une quantité est `< 1`, ou si `code_promo` (après `.strip().upper()`) est inconnu (`"Code promo inconnu"`).
- **Règles métier** :
  - `BIENVENUE10` : 10 % du sous-total.
  - `ETE15` : 15 % du sous-total uniquement si `sous_total >= 10_000`, sinon `0`.
  - Livraison : `0` si `sous_total - rabais >= 7_500`, sinon `999`.

# FORMAT
- Ne fournir que l'implémentation dans `facture.py` en conservant exactement la signature de `calculer_facture` et les clés du dictionnaire retourné (`"sous_total"`, `"rabais"`, `"livraison"`, `"tps"`, `"tvq"`, `"total"`).
- Utiliser uniquement la fonction publique `calculer_facture` accompagnée de fonctions privées (préfixées par `_`, par ex. `_arrondir_moitie_haut`) si nécessaire.
- Ne pas modifier le fichier de tests `test_facture.py`.

# EXEMPLES
1. **Commande standard avec code promo (`BIENVENUE10`)** :
   - Entrée : `lignes = [{"produit": "écran", "prix": 18999, "quantite": 1}, {"produit": "câble", "prix": 1299, "quantite": 2}]`, `code_promo = "BIENVENUE10"`
   - Détail : `sous_total = 21597`, `rabais = 2160` (10 % de 21 597 = 2 159,7 → 2 160), `livraison = 0` (21 597 - 2 160 = 19 437 ≥ 7 500), `tps = 972` (5 % de 19 437 = 971,85 → 972), `tvq = 1939` (9,975 % de 19 437 = 1 938,84075 → 1 939)
   - Sortie attendue : `{"sous_total": 21597, "rabais": 2160, "livraison": 0, "tps": 972, "tvq": 1939, "total": 22348}`

2. **Cas limite d'arrondi demi vers le haut** :
   - Entrée : `lignes = [{"produit": "article", "prix": 11, "quantite": 1}]`, `code_promo = None`
   - Détail : `sous_total = 11`, `rabais = 0`, `livraison = 999`, `base_taxable = 1010`, `tps = 51` (5 % de 1 010 = 50,5 → 51), `tvq = 101` (9,975 % de 1 010 = 100,7475 → 101)
   - Sortie attendue : `{"sous_total": 11, "rabais": 0, "livraison": 999, "tps": 51, "tvq": 101, "total": 1162}`
```[cite: 1, 2, 3]