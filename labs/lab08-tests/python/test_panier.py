"""Vos tests du panier. Remplacez ce test par les vôtres (voir README).

    pytest labs/lab08-tests --cov=panier --cov-branch --cov-report=term-missing
    python labs/lab08-tests/python/mutants.py
"""

import pytest

from panier import Panier, Produit, StockInsuffisant

CLAVIER = Produit("KB-01", "Clavier", 4_999, stock=10)


def test_panier_vide() -> None:
    assert Panier().total() == 0


def test_ajouter_un_article() -> None:
    panier = Panier()
    panier.ajouter(CLAVIER)
    assert panier.nombre_articles() == 1


def test_ajouter_cumule_les_quantites() -> None:
    panier = Panier()
    panier.ajouter(CLAVIER, 2)
    panier.ajouter(CLAVIER, 3)

    assert panier.lignes == {CLAVIER.sku: 5}
    assert panier.nombre_articles() == 5


def test_ajouter_refuse_une_quantite_nulle() -> None:
    panier = Panier()

    with pytest.raises(ValueError):
        panier.ajouter(CLAVIER, 0)

    assert panier.lignes == {}


def test_ajouter_accepte_exactement_la_quantite_maximale() -> None:
    produit = Produit("MAX-01", "Produit", 100, stock=99)
    panier = Panier()

    panier.ajouter(produit, 99)

    assert panier.lignes == {produit.sku: 99}


def test_ajouter_refuse_de_depassement_de_la_quantite_maximale() -> None:
    produit = Produit("MAX-02", "Produit", 100, stock=100)
    panier = Panier()

    with pytest.raises(ValueError):
        panier.ajouter(produit, 100)


def test_ajouter_refuse_de_depassement_du_stock_sans_modifier_le_panier() -> None:
    panier = Panier()

    with pytest.raises(StockInsuffisant):
        panier.ajouter(CLAVIER, 11)

    assert panier.lignes == {}
    assert panier.catalogue == {}


def test_retirer_une_partie_des_unites() -> None:
    panier = Panier()
    panier.ajouter(CLAVIER, 3)

    panier.retirer(CLAVIER.sku, 1)

    assert panier.lignes == {CLAVIER.sku: 2}


def test_retirer_toutes_les_unites_supprime_la_ligne() -> None:
    panier = Panier()
    panier.ajouter(CLAVIER, 3)

    panier.retirer(CLAVIER.sku, 3)

    assert panier.lignes == {}


def test_retirer_un_sku_absent_leve_key_error() -> None:
    with pytest.raises(KeyError):
        Panier().retirer("ABSENT")


def test_appliquer_code_promo_est_insensible_a_la_casse() -> None:
    panier = Panier()

    panier.appliquer_code("moins10")

    assert panier.code_promo == "MOINS10"


def test_appliquer_un_code_promo_inconnu_leve_value_error() -> None:
    with pytest.raises(ValueError):
        Panier().appliquer_code("INCONNU")


def test_sous_total_rabais_et_total_avec_code_moins10() -> None:
    panier = Panier()
    panier.ajouter(CLAVIER)
    panier.appliquer_code("MOINS10")

    assert panier.sous_total() == 4_999
    assert panier.rabais() == 499
    assert panier.total() == 4_999 - 499 + 799


def test_livraison_est_facturee_sous_le_seuil() -> None:
    panier = Panier()
    panier.ajouter(CLAVIER)

    assert panier.livraison() == 799


def test_livraison_est_gratuite_exactement_au_seuil() -> None:
    produit = Produit("SEUIL-01", "Produit", 5_000, stock=1)
    panier = Panier()
    panier.ajouter(produit)

    assert panier.livraison() == 0


def test_livraison_promo_est_gratuite_sous_le_seuil() -> None:
    panier = Panier()
    panier.ajouter(CLAVIER)
    panier.appliquer_code("LIVRAISON")

    assert panier.livraison() == 0


def test_livraison_gratuite_tient_compte_du_rabais() -> None:
    produit = Produit("SEUIL-02", "Produit", 5_555, stock=1)
    panier = Panier()
    panier.ajouter(produit)
    panier.appliquer_code("MOINS10")

    assert panier.sous_total() - panier.rabais() == 5_000
    assert panier.livraison() == 0
