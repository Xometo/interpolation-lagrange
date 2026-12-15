#include <stdio.h>

//Fonction fournie pour écrire un tableau 1D de float dans un fichier CSV
int writetofile_float_1D (int N, float tableau[], char name[]) {
    FILE * pFile;
    int j;
    pFile = fopen(name, "w");
    if (pFile == NULL) {
        printf("Erreur d'ouverture du fichier : %s\n", name);
    } else {
        for (j = 0; j < N; j++) {
            fprintf(pFile, "%f\n", tableau[j]);
        }
        fclose(pFile);
    }
    return 0;
}

int main() {


    //Variables
    // Tableaux des données expérimentales
    //temps[11] contient les instants mesurés (valeurs données dans l'énoncé)
    float temps[11] = {0, 0.4412, 0.6116, 0.7626, 0.9086, 1.0121, 1.1016, 1.1940, 1.2807, 1.3560, 1.4114};
    // distance[11] contient les distances mesurées correspondantes
    float distance[11] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
    // Tableaux pour les résultats
    // temps_interpol[71] contiendra les temps interpolés, espacés de 0.02 secondes entre 0 et 1.40 s
    float temps_interpol[71];
    // distance_interpol[71] contiendra les distances interpolées associées à chaque temps_interpol[k]
    float distance_interpol[71];
    // Variables pour les boucles et calculs
    int i, j, k;
    float t;
    float produit_lagrange;
    float poly_lagrange;


    //Instructions
    // Initialisation des tableaux à 0 pour pouvoir affecter des valeur ensuite 
    //La boucle s'arrête après 71 tours, car on veut 71 points (de 0 à 1.40 s, par pas de 0.02 s)
    for (i = 0; i <= 70; i=i+1) {
        temps_interpol[i] = 0;
        distance_interpol[i] = 0;
    }

    // Boucle pour remplir les tableaux interpolés
    //La condition de sortie est : k <= 70 (car on veut exactement 71 points)
    for (k = 0; k <= 70; k=k+1) {
        // t augmente de 0.02 à chaque tour
        t = 0.02 * k;
        temps_interpol[k] = t;

        // Initialisation de la somme du polynôme de Lagrange
        poly_lagrange = 0;

        // Calcul de la distance interpolée à l'instant t
        // On somme tous les termes du polynôme de Lagrange (de j = 0 à 10)
        for (j = 0; j < 11; j=j+1) {
            produit_lagrange = 1;

            // Calcul du coefficient Lj(t)
            // On calcule le produit de tous les coefficients sauf i = j
            for (i = 0; i < 11; i=i+1) {
                if (i != j) {
                    produit_lagrange = produit_lagrange * (t - temps[i]) / (temps[j] - temps[i]);
                }
            }
        
            poly_lagrange = poly_lagrange + distance[j] * produit_lagrange;
        }
        // Les deux boucles s’arrêtent après avoir parcouru les 11 points expérimentaux
        // Stockage du résultat
        distance_interpol[k] = poly_lagrange;
    }

    // Écriture des résultats dans des fichiers CSV
    writetofile_float_1D(71, temps_interpol, "temps_interpol.csv");
    writetofile_float_1D(71, distance_interpol, "distance_interpol.csv");


    return 0;
}
