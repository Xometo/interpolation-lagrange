import matplotlib.pyplot as plt

# Tableau de 11 valeurs des temps mesurés d'après le tableau des données expérimentales de l'énoncé
temps = [0, 0.4412, 0.6116, 0.7626, 0.9086, 1.0121, 1.1016, 1.1940, 1.2807, 1.3560, 1.4114]

# Tableau des distances mesurées d'après le tableau des données expérimentales de l'énoncé
distance = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Création des tableaux vides pour les temps et les distances interpolées
temps_interpol = []
distance_interpol = []
# Initialisation des tableaux à 0 avec une boucle "for"
# Même si on pourrait directement ajouter les valeurs avec .append(t) au moment du calcul,
# j'ai choisi ici de pré-remplir les deux tableaux avec des zéros pour respecter la logique de l'algorithme écrit à la main.
# Cela me permet de manipuler les tableaux par indices (ex: temps_interpol[k] = t) 
# Condition d’arrêt : k <= 70, pour inclure 1.40
for i in range(71):
    temps_interpol.append(0)
    distance_interpol.append(0)

# Initialisation de t qui va prendre les valeurs de 0 à 1.4 par un pas de 0.02
t = 0

# Boucle permettant de parcourir les tableaux des temps et distances interpolées
# Condition d’arrêt : k <= 70, pour inclure 1.40
for k in range(71):
    # t augmente de 0.02 à chaque tour de boucle
    t = 0.02 * k
    # Affectation de la valeur de t dans le tableau contenant les temps interpolés
    temps_interpol[k] = t
    # Initialisation de l'interpolation lagrangienne
    poly_lagrange = 0

    # Boucle permettant de calculer la valeur de la distance interpolée à l'instant t
    # Condition d’arrêt : j <= 10, pour inclure les 11 points expérimentaux
    for j in range(11):
        # Initialisation du produit de Lagrange
        produit_lagrange = 1

        # Boucle permettant de calculer le coefficient Lj(t) nécessaire pour calculer le polynôme
        # On ne réalise aucun calcul l’indice i == j
        for i in range(11):
            if i != j:
                # Application de la formule du coefficient Lj(t)
                produit_lagrange = produit_lagrange * (t - temps[i]) / (temps[j] - temps[i])

        # Réalisation de la somme du produit des coefficients calculés précédemment avec la distance
        # afin d’obtenir la distance interpolée à l’instant t
        poly_lagrange = poly_lagrange + distance[j] * produit_lagrange

    # Affectation de la distance interpolée dans le tableau
    distance_interpol[k] = poly_lagrange

#Tracé des points et de la courbe

# Crée une nouvelle figure (graphique)
plt.figure()

# Trace la courbe bleue représentant les distances interpolées (résultats du calcul)
# - axe X : temps interpolés
# - axe Y : distances interpolées
# - label : nom de cette courbe dans la légende
plt.plot(temps_interpol, distance_interpol, label="Interpolation de Lagrange", color="blue")

# Affiche les points expérimentaux en rouge (les vraies mesures)
# - axe X : temps mesurés
# - axe Y : distances mesurées
# - label : nom de ces points dans la légende
plt.scatter(temps, distance, color="red", label="Données expérimentales")

# Ajoute un titre à l’axe horizontal
plt.xlabel("Temps (s)")

# Ajoute un titre à l’axe vertical
plt.ylabel("Distance (m)")

# Ajoute un titre principal au graphique
plt.title("Interpolation Lagrangienne")

# Affiche la légende (explication des courbes et points)
plt.legend()

# Active une grille de fond pour mieux lire les valeurs
plt.grid(True)

# Affiche la figure (ouvre la fenêtre du graphique)
plt.show()
