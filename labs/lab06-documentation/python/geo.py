"""Outils géographiques basés sur des coordonnées latitude-longitude.

Ce module fournit le calcul des distances entre points, la recherche de
points dans un rayon, la recherche du point le plus proche et le formatage
des coordonnées.
"""

from dataclasses import dataclass
from math import asin, cos, radians, sin, sqrt

RAYON_TERRE_KM = 6371.0


@dataclass(frozen=True)
class Point:
    """Représente un point géographique nommé.

    Attributes:
        nom: Nom du point.
        lat: Latitude en degrés.
        lon: Longitude en degrés.
    """

    nom: str
    lat: float
    lon: float


def distance_km(a: Point, b: Point) -> float:
    """Calcule la distance en kilomètres entre deux points géographiques.

    Args:
        a: Premier point, avec sa latitude et sa longitude en degrés.
        b: Second point, avec sa latitude et sa longitude en degrés.

    Returns:
        La distance entre les deux points, arrondie au dixième de kilomètre.

    Example:
        >>> distance_km(
        ...     Point("Montréal", 45.5019, -73.5674),
        ...     Point("Québec", 46.8139, -71.2080),
        ... )
        233.0
    """
    dlat = radians(b.lat - a.lat)
    dlon = radians(b.lon - a.lon)
    h = sin(dlat / 2) ** 2 + cos(radians(a.lat)) * cos(radians(b.lat)) * sin(dlon / 2) ** 2
    return round(2 * RAYON_TERRE_KM * asin(sqrt(h)), 1)


def dans_le_rayon(centre: Point, points: list[Point], rayon_km: float) -> list[Point]:
    """Retourne les points situés dans un rayon autour d'un centre.

    Args:
        centre: Point depuis lequel les distances sont calculées.
        points: Points à comparer au centre.
        rayon_km: Rayon maximal inclus, exprimé en kilomètres.

    Returns:
        Les points dans le rayon, triés du plus proche au plus éloigné.

    Raises:
        ValueError: Si le rayon est négatif.

    Example:
        >>> montreal = Point("Montréal", 45.5019, -73.5674)
        >>> ottawa = Point("Ottawa", 45.4215, -75.6972)
        >>> [point.nom for point in dans_le_rayon(montreal, [ottawa], 200)]
        ['Ottawa']
    """
    if rayon_km < 0:
        raise ValueError("rayon négatif")
    return sorted((p for p in points if distance_km(centre, p) <= rayon_km), key=lambda p: distance_km(centre, p))


def plus_proche(origine: Point, points: list[Point]) -> Point | None:
    """Trouve le point le plus proche d'une origine.

    Args:
        origine: Point de référence.
        points: Points parmi lesquels rechercher le plus proche.

    Returns:
        Le point le plus proche, distinct de l'origine, ou None si aucun
        candidat n'est disponible.

    Example:
        >>> montreal = Point("Montréal", 45.5019, -73.5674)
        >>> quebec = Point("Québec", 46.8139, -71.2080)
        >>> ottawa = Point("Ottawa", 45.4215, -75.6972)
        >>> plus_proche(montreal, [montreal, quebec, ottawa]).nom
        'Ottawa'
    """
    candidats = [p for p in points if p != origine]
    return min(candidats, key=lambda p: distance_km(origine, p), default=None)


def format_coordonnees(p: Point) -> str:
    """Formate les coordonnées géographiques d'un point.

    Args:
        p: Point dont les coordonnées doivent être formatées.

    Returns:
        Une chaîne contenant la latitude et la longitude avec quatre décimales
        et les indications des directions cardinales.

    Example:
        >>> point = Point("Montréal", 45.5019, -73.5674)
        >>> format_coordonnees(point)
        '45.5019° N, 73.5674° O'
    """
    ns = "N" if p.lat >= 0 else "S"
    eo = "E" if p.lon >= 0 else "O"
    return f"{abs(p.lat):.4f}° {ns}, {abs(p.lon):.4f}° {eo}"
