"""Lab 05 — Analyse d'une liste de diffusion.

Correct, testé… et beaucoup trop lent sur les 200 000 abonnés de la vraie liste.
"""

from collections import Counter
from heapq import nsmallest


def normaliser(courriel: str) -> str:
    return courriel.strip().lower()


def dedoublonner(courriels: list[str]) -> list[str]:
    resultat = []
    vus = set()
    for courriel in courriels:
        normalise = normaliser(courriel)
        if normalise not in vus:
            vus.add(normalise)
            resultat.append(normalise)
    return resultat


def top_domaines(courriels: list[str], n: int = 3) -> list[tuple[str, int]]:
    comptes = Counter(normaliser(c).split("@")[1] for c in courriels)
    cle = lambda element: (-element[1], element[0])
    if n < 0:
        return sorted(comptes.items(), key=cle)[:n]
    return nsmallest(n, comptes.items(), key=cle)


def communs(liste_a: list[str], liste_b: list[str]) -> list[str]:
    b = {normaliser(courriel) for courriel in liste_b}
    return [courriel for courriel in dedoublonner(liste_a) if courriel in b]
