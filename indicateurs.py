
def calculer_marge(prix_vente, prix_achat):
    if prix_vente < 0 or prix_achat < 0:
        raise ValueError("Les prix doivent etre positifs")
    return prix_vente - prix_achat


def calculer_tva(montant_ht, taux_tva):
    if montant_ht < 0 or taux_tva < 0:
        raise ValueError("Les valeurs doivent etre positives")
    montant_tva = montant_ht * taux_tva / 100
    return round(montant_tva, 2)


def calculer_interets(capital, taux, duree):
    if capital < 0 or taux < 0 or duree < 0:
        raise ValueError("Les valeurs doivent etre positives")
    return capital * taux * duree / 100


def calculer_total_ventes(ventes):
    if any(vente < 0 for vente in ventes):
        raise ValueError("Les ventes doivent etre positives")
    return sum(ventes)
