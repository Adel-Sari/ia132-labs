# Module geographique `geo.py`

## But

Ce module fournit quatre operations geographiques simples :

- calculer une distance en kilometres avec `distance_km`;
- trouver les points situes dans un rayon avec `dans_le_rayon`;
- trouver le point le plus proche avec `plus_proche`;
- afficher des coordonnees avec `format_coordonnees`.

Les points sont representes par la classe `Point`, avec un nom, une latitude
et une longitude exprimees en degres.

## Installation

Aucune dependance externe n'est necessaire. Python doit fournir la bibliotheque
standard.

Depuis la racine du depot, placez le dossier du module dans le chemin Python
ou executez l'exemple depuis le dossier `python` :

```powershell
cd labs/lab06-documentation/python
python
```

## Exemple

```python
from geo import Point, dans_le_rayon, distance_km, format_coordonnees

montreal = Point("Montréal", 45.5019, -73.5674)
quebec = Point("Québec", 46.8139, -71.2080)
ottawa = Point("Ottawa", 45.4215, -75.6972)

print(distance_km(montreal, quebec))
# 233.0

points = dans_le_rayon(montreal, [quebec, ottawa], 200)
print([point.nom for point in points])
# ['Ottawa']

print(format_coordonnees(montreal))
# '45.5019° N, 73.5674° O'
```

## Limites connues

- Les distances utilisent la formule haversine avec un rayon terrestre fixe
  de 6371 km. Elles sont donc donnees pour une approximation de la Terre
  comme sphere.
- Les distances sont arrondies au dixieme de kilometre.
- La fonction `dans_le_rayon` inclut les points dont la distance est egale
  au rayon et elle trie les resultats du plus proche au plus eloigne.
- `dans_le_rayon` leve `ValueError` si `rayon_km` est negatif.
- `plus_proche` exclut les points egaux a l'origine. Elle retourne `None`
  lorsqu'il ne reste aucun candidat.
- Le module ne valide pas les plages de latitude et de longitude.
- `format_coordonnees` affiche quatre decimales et utilise `N`/`S` pour la
  latitude ainsi que `E`/`O` pour la longitude.
