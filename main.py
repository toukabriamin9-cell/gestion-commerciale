
from indicateurs import (
    calculer_marge,
    calculer_tva,
    calculer_interets,
    calculer_total_ventes
)


def afficher_menu():
    print("\n===== GESTION COMMERCIALE =====")
    print("1. Calcul de la marge commerciale")
    print("2. Calcul de la TVA")
    print("3. Calcul des interets")
    print("4. Calcul du total des ventes")
    print("5. Quitter")


while True:
def afficher_menu():
    print("\n" + "=" * 40)
    print("       BOITE A OUTILS COMMERCIALE")
    print("=" * 40)
    print("1. Calcul de la marge commerciale")
    print("2. Calcul de la TVA")
    print("3. Calcul des interets")
    print("4. Calcul du total des ventes")
    print("5. Quitter")
    print("=" * 40)
        choix = input("Votre choix : ")

    if choix == "1":
        prix_achat = float(input("Prix d'achat : "))
        prix_vente = float(input("Prix de vente : "))

        marge = calculer_marge(prix_vente, prix_achat)
        print("La marge commerciale est :", marge)

    elif choix == "2":
        montant_ht = float(input("Montant HT : "))
        taux = float(input("Taux de TVA (%) : "))

        tva = calculer_tva(montant_ht, taux)
        print("Montant de la TVA :", tva)
        print("Montant TTC :", montant_ht + tva)

    elif choix == "3":
        capital = float(input("Capital : "))
        taux = float(input("Taux d'interet (%) : "))
        duree = float(input("Duree (annees) : "))

        interets = calculer_interets(capital, taux, duree)
        print("Les interets sont :", interets)

    elif choix == "4":
        ventes = []
        nombre = int(input("Nombre de ventes : "))

        for i in range(nombre):
            vente = float(input(f"Montant de la vente {i + 1} : "))
            ventes.append(vente)

        total = calculer_total_ventes(ventes)
        print("Le total des ventes est :", total)

    elif choix == "5":
        print("Merci d'avoir utilise notre programme !")
        break

    else:
        print("Choix invalide. Reessayez.")
