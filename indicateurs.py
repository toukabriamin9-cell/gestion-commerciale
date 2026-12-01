def calculer_marge(prix_vente, prix_achat):
    return prix_vente - prix_achat


def calculer_tva(montant_ht, taux_tva):
    return montant_ht * taux_tva / 100


def calculer_interets(capital, taux, duree):
    return capital * taux * duree / 100


def calculer_total_ventes(ventes):
    return sum(ventes)