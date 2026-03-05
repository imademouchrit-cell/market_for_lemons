from random import randint
import matplotlib.pyplot as plt

# Introduction
print("SIMULATION : Effondrement d'un marché avec vendeurs qui quittent")
print("Les vendeurs se retirent du marché si le prix proposé est bien inférieur à la qualité de leur voiture.")
print()

# Initialisation
nbr_voitures = 50
prix_min = 5000
prix_max = 50000
facteur_acheteur = 1.1
voitures = [randint(prix_min, prix_max) for i in range(nbr_voitures)]
ventes_totales = 0
voitures_vendues = []
iteration = 0
max_iterations = 20
marche_effondre = False

# Historique pour les graphiques
historique_prix = []
historique_voitures = []
historique_ventes = []

# Simulation
while not marche_effondre and iteration < max_iterations:
    print("------ Itération", iteration + 1, "------")

    if len(voitures) == 0:
        print("Plus de voitures sur le marché.")
        break

    # Moyenne estimée
    somme = 0
    for i in range(len(voitures)):
        somme = somme + voitures[i]
    qualite_moyenne = somme / len(voitures)

    prix_propose = qualite_moyenne * facteur_acheteur

    print("Qualité moyenne estimée :", int(qualite_moyenne))
    print("Prix proposé par les acheteurs :", int(prix_propose))

    # Vente et retrait des vendeurs
    vendues = []
    nouvelles_voitures = []

    for i in range(len(voitures)):
        voiture = voitures[i]
        if voiture <= prix_propose:
            vendues = vendues + [voiture]
        elif voiture > prix_propose * 1.2:
            print("Le vendeur avec voiture de qualité", voiture, "quitte le marché (trop bon pour ce prix).")
        else:
            nouvelles_voitures = nouvelles_voitures + [voiture]

    print("Nombre de voitures vendues cette itération :", len(vendues))
    if len(vendues) > 0:
        print("Voitures vendues :", vendues)
    else:
        print("Aucune vente.")

    ventes_totales = ventes_totales + len(vendues)
    voitures_vendues = voitures_vendues + vendues

    # Décote des voitures restantes
    voitures = []
    for i in range(len(nouvelles_voitures)):
        voiture_devaluee = int(nouvelles_voitures[i] * 0.97)
        voitures = voitures + [voiture_devaluee]

    # Enregistrement pour les graphiques
    historique_prix = historique_prix + [int(prix_propose)]
    historique_voitures = historique_voitures + [len(voitures)]
    historique_ventes = historique_ventes + [len(vendues)]

    print("Voitures restantes sur le marché :", voitures)
    print("Nombre de voitures restantes :", len(voitures))
    print()

    if len(vendues) == 0:
        marche_effondre = True
        print("Le marché s'effondre, plus aucun vendeur n'accepte le prix proposé.")

    iteration = iteration + 1

# Résumé
print("====== FIN DE LA SIMULATION ======")
print("Nombre d'itérations :", iteration)
print("Nombre total de ventes :", ventes_totales)
if ventes_totales > 0:
    somme_ventes = 0
    for i in range(len(voitures_vendues)):
        somme_ventes = somme_ventes + voitures_vendues[i]
    moyenne_ventes = somme_ventes / len(voitures_vendues)
    print("Qualité moyenne des voitures vendues :", int(moyenne_ventes))
print("Nombre de voitures restantes :", len(voitures))


# Graphiques
iterations_axe = list(range(1, len(historique_prix) + 1))

# Graphique 1 : Evolution du prix proposé
plt.figure(figsize=(8, 5))
plt.plot(iterations_axe, historique_prix, color='blue', marker='o', linewidth=2)
plt.title("Evolution du prix proposé par les acheteurs")
plt.xlabel("Itération")
plt.ylabel("Prix proposé (€)")
plt.tight_layout()
plt.show()

# Graphique 2 : Evolution du nombre de voitures restantes
plt.figure(figsize=(8, 5))
plt.plot(iterations_axe, historique_voitures, color='red', marker='o', linewidth=2)
plt.title("Evolution du nombre de voitures restantes sur le marché")
plt.xlabel("Itération")
plt.ylabel("Nombre de voitures")
plt.tight_layout()
plt.show()

# Graphique 3 : Ventes par itération
plt.figure(figsize=(8, 5))
plt.bar(iterations_axe, historique_ventes, color='green', edgecolor='black')
plt.title("Nombre de ventes par itération")
plt.xlabel("Itération")
plt.ylabel("Voitures vendues")
plt.tight_layout()
plt.show()
